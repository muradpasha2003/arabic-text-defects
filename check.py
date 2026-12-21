#!/usr/bin/env python3
"""Keep the log honest: entry states, the index, and the counts must agree.

The counts are written twice, once in English and once in Arabic. Both are checked against
the entries; only the English one used to be, so the Arabic line could drift and CI stayed
green.

Run `python3 check.py` to verify (exit 1 on any disagreement) and
`python3 check.py --write` to regenerate the count sentences from the entries.
"""
import re, sys, os, glob

ROOT = os.path.dirname(os.path.abspath(__file__))

def classify(text):
    t = text.lower()
    if 'not filed' in t or 'reproduced, not filed' in t: return 'not_filed'
    if 'withdrawn' in t: return 'withdrawn'
    if 'duplicate' in t: return 'duplicate'
    if 'ruled' in t or 'not planned' in t: return 'ruled'
    if 'merged' in t or 'fixed,' in t: return 'merged'
    return 'open'

def entries():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, '*.md'))):
        name = os.path.basename(path)
        if name == 'README.md': continue
        m = re.match(r'(?:(\d+)-)?(\d{2})-', name)
        if not m: continue
        body = open(path, encoding='utf-8').read()
        st = re.search(r'\*\*State\*\*\s*(.+)', body)
        out.append({'num': m.group(2), 'file': name, 'state': st.group(1).strip() if st else '',
                    'kind': classify(st.group(1) if st else '')})
    return out

def index_rows():
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    rows = re.findall(r'<tr><td class="n">(\d+)</td><td>(.*?)</td><td><a href="([^"]+)">(.*?)</a></td><td class="s">(.*?)</td></tr>', html, re.S)
    return {r[0].zfill(2): {'slug': r[2].rsplit('/',1)[-1], 'state': re.sub(r'\s+',' ',r[4]).strip()} for r in rows}

def counts(es):
    c = {'merged':0,'duplicate':0,'ruled':0,'withdrawn':0,'open':0,'not_filed':0}
    for e in es: c[e['kind']] = c.get(e['kind'],0)+1
    return c

ARABIC_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')


def arabic_sentence(s):
    """The Arabic count sentence: the paragraph with class "ar" in the page.

    It used to be located by its closing words, which is why a rewrite of those words left the
    sentence unchecked and unfixable: the pattern stopped matching and --write silently did
    nothing. The paragraph element is a stable place to look.
    """
    m = re.search(r'<p class="ar">(.*?)</p>', s, re.S)
    return m.group(1) if m else None


def arabic_numbers(sentence):
    """The numbers the Arabic sentence states, in the order it states them.

    Arabic-Indic digits are converted first, so ١٦ ديسمبر counts like 16 December. The date is
    the eighth number in the sentence and is dropped by comparing only the first seven.
    """
    return [int(n) for n in re.findall(r'\d+', sentence.translate(ARABIC_DIGITS))]


def sentences(c, total):
    upstream = total - c['not_filed']
    en = (f"{total} defects. {upstream} were reported upstream: {c['merged']} merged, "
          f"{c['duplicate']} closed as duplicates, {c['ruled']} closed with the maintainer ruling the code correct, "
          f"{c['withdrawn']} withdrawn on 16 December, and {c['open']} still open. "
          f"Entries not filed upstream were reproduced directly in the code.")
    return en

def main():
    es = entries(); idx = index_rows(); c = counts(es); total = len(es)
    upstream = total - c['not_filed']
    problems = []
    for e in es:
        row = idx.get(e['num'])
        if not row:
            problems.append(f"entry {e['num']} has no index row"); continue
        if row['slug'] != e['file']:
            problems.append(f"entry {e['num']}: index links {row['slug']}, file is {e['file']}")
        if classify(row['state']) != e['kind']:
            problems.append(f"entry {e['num']} ({e['file']}): the index row says {row['state']!r}, which reads as {classify(row['state'])}, "
                            f"but the entry's own State line says {e['state']!r}, which reads as {e['kind']}. "
                            f"Open both and make them say what the pull request or issue actually is.")
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    order = [int(n) for n in re.findall(r'<td class="n">(\d+)</td>', html)]
    if order != sorted(order):
        problems.append(f"index.html: the rows are out of order: {order}. The log is numbered, so the table has to read 01, 02, 03 ... in that order.")
    for num in idx:
        if num not in {e['num'] for e in es}:
            problems.append(f"index row {num} has no entry file")

    en = sentences(c, total)
    ar = (f"{total} عيب. {total - c['not_filed']} منهم مبلَّغ عنهم upstream: "
          f"{c['merged']} مدمجين، و{c['duplicate']} اتقفلوا كتكرار، و{c['ruled']} اتقفل بعد ما المشرف حكم إن الكود صح، "
          f"و{c['withdrawn']} اترجعوا ١٦ ديسمبر، و{c['open']} لسه مفتوحين. "
          f"والمدخلات اللي مش مبلَّغ عنها upstream اتعملها إعادة إنتاج مباشرة في الكود.")
    for f in ('index.html', 'README.md'):
        p = os.path.join(ROOT, f)
        s = open(p, encoding='utf-8').read()
        pat = re.compile(r'\w+ defects(\.\s+\w+ were reported upstream:|, \w+ of them reported upstream\.).*?(not filed anywhere\.|reproduced directly in the code\.)', re.S)
        if not pat.search(s):
            problems.append(f"{f}: count sentence not found")
            continue
        current = pat.search(s).group(0)
        if current.strip() != en.strip():
            problems.append(f"{f}: the count sentence does not match the entries.\n"
                            f"      in the file: {current.strip()[:160]}\n"
                            f"      from the entries: {en.strip()[:160]}\n"
                            f"      fix with: python3 check.py --write")
        got_ar = arabic_sentence(s)
        if got_ar is None and f == 'index.html':
            problems.append(f"{f}: the Arabic count sentence not found")
        elif got_ar is not None:
            # Compare the numbers in the order the sentence states them, against the numbers in
            # the sentence generated from the entries. The date sits in the middle of both, so
            # this needs no rule about which number is which.
            got, want = arabic_numbers(got_ar), arabic_numbers(ar)
            if got != want:
                problems.append(f"{f}: the Arabic count sentence does not match the entries.\n"
                                f"      in the file: {got}\n"
                                f"      from the entries: {want}\n"
                                f"      fix with: python3 check.py --write")
        if '--write' in sys.argv:
            s = pat.sub(en, s, count=1)
            s = re.sub(r'(<p class="ar">).*?(</p>)', lambda m: m.group(1) + ar + m.group(2), s, count=1, flags=re.S)
            open(p,'w',encoding='utf-8').write(s)

    print(f"entries: {total} | merged {c['merged']} duplicates {c['duplicate']} ruled {c['ruled']} withdrawn {c['withdrawn']} open {c['open']} not-filed {c['not_filed']}")
    if problems:
        print('PROBLEMS:')
        for p in problems: print('  -', p)
        return 1
    print('index and entries agree')
    return 0

if __name__ == '__main__':
    sys.exit(main())
