# Arabic text defects

A log of defects found in Arabic text handling, one file per defect. Every entry has the symptom
in a sentence, the smallest case anyone can run, the root cause, the fix, and the upstream report
with its current state.

28 defects. 26 were reported upstream: 16 merged, 3 closed as duplicates, 1 closed with the maintainer ruling the code correct, 4 withdrawn on 16 December, and 2 still open. Entries not filed upstream were reproduced directly in the code. Nothing here is described as fixed until the maintainer's own repository says so, and an
open pull request is written as open.

| # | Project | Defect | State |
| --- | --- | --- | --- |
| [01](2-01-arabic-persian-reshaper-alef-maksura.md) | soimy/arabic-persian-reshaper v1.0.1 | alef maksura maps to a Uighur ligature code point | fixed, merged 14 Dec 2026 |
| [02](3-02-arabic-persian-reshaper-zwj.md) | soimy/arabic-persian-reshaper v1.0.1 | ZWJ does not join | fixed, merged 17 Dec 2026 via PR 14, released in 1.1.0 on 18 Dec 2026 |
| [03](4-03-arabic-persian-reshaper-lam-alef-mark.md) | soimy/arabic-persian-reshaper v1.0.1 | a mark between lam and alef is dropped and the alef is drawn twice | fixed, merged 17 Dec 2026 via PR 14, released in 1.1.0 on 18 Dec 2026 |
| [04](5-04-lvgl-hamza-isolated-form.md) | lvgl/lvgl, master after #11074, LV_USE_ARABIC_PERSIAN_CHARS=1 | U+0621 HAMZA never gets its isolated presentation form | open |
| [05](6-05-javascript-arabic-reshaper-zwj.md) | louy/Javascript-Arabic-Reshaper | ZWJ is not join-causing | open |
| [06](7-06-python-arabic-reshaper-keyerror.md) | mpcabd/python-arabic-reshaper | KeyError when every ligature is disabled individually | withdrawn 16 Dec 2026 |
| [07](8-07-python-arabic-reshaper-skipped-candidate.md) | mpcabd/python-arabic-reshaper | a ligature that starts inside a skipped candidate is never tried | withdrawn 16 Dec 2026 |
| [08](9-08-adhan-js-dhuhr-asr-collapse.md) | batoulapps/adhan-js | minute adjustments can collapse dhuhr and asr into the same minute | merged 16 Dec 2026 via 251 |
| [09](09-luxcod1-arabic-word-boundaries.md) | yasseralayub-cloud/luxcod1 | ASCII word boundaries never match Arabic, so the profanity filter is a substring matcher | withdrawn 16 Dec 2026 |
| [10](10-nextjs-non-latin1-route-segments.md) | vercel/next.js | a route segment outside Latin-1 takes the whole build down | closed as a duplicate 15 Dec 2026 |
| [11](11-pipx-manual-page-owned-by-another-environment.md) | pypa/pipx | a manual page is reported available while its link belongs to another environment | fixed, merged 17 Dec 2026 via PR 2765 |
| [12](12-tathabbut-boundary-test.md) | FekyBaz/Tathabbut | nothing in the suite held the Arabic word boundaries in place | merged 15 Dec 2026, test-only |
| [13](13-mybott-arabic-normalization.md) | 1Dmar/Mybott | a blocked Arabic word passes by changing one character | withdrawn 16 Dec 2026 |
| [14](14-open-tarteel-provider-switches.md) | adelpro/open-tarteel | provider switches in the filters sheet could drift from Settings | closed as a duplicate 15 Dec 2026 |
| [15](15-fonttools-svg-path-tokenizer.md) | fonttools/fonttools | the SVG path tokenizer splits valid numbers and rejects newlines between arc flags | closed as a duplicate 15 Dec 2026 |
| [16](16-fonttools-ufo-filename-iterables.md) | fonttools/fonttools | the UFO filename helpers consume the iterable they are checking against | closed 15 Dec 2026, maintainer ruled the code correct |
| [17](17-kfgqpc-hafs-uthmanic-marks-at-letter-size.md) | KFGQPC HAFS Uthmanic Script (UthmanicHafs1Ver18.ttf) | three Quranic marks draw at letter size and advance the line | reproduced, not filed |
| [18](18-farsi-yeh-arabic-shaper.md) | soimy/arabic-persian-reshaper v1.0.1 | Farsi yeh is shaped to the Arabic yeh final form | fixed, merged 17 Dec 2026 via PR 14, released in 1.1.0 on 18 Dec 2026 |
| [19](19-lam-zwj-alef-ligature.md) | soimy/arabic-persian-reshaper v1.0.1 | a ZWJ between lam and alef falls through the ligature branch | fixed, merged 17 Dec 2026 via PR 14, released in 1.1.0 on 18 Dec 2026 |
| [20](20-tathabbut-api-reads-a-different-text.md) | FekyBaz/Tathabbut, `backend/src/tathabbut_api/classifier.py` | the API allows the phrase the extension hides, because it reads a different text | fixed, merged 18 Dec 2026 via PR 24 |
| [21](21-tathabbut-congratulation-hidden.md) | FekyBaz/Tathabbut, `extension/src/policy.ts` | congratulating someone is hidden as severe profanity | fixed, merged 18 Dec 2026 via PR 25 |
| [23](23-tathabbut-punctuation-boundary.md) | FekyBaz/Tathabbut, `extension/src/policy.ts` | a one-word comment with an Arabic semicolon passes while the word alone hides | fixed, merged 21 Dec 2026 via PR 31 |
| [24](24-heh-with-yeh-above-missing.md) | soimy/arabic-persian-reshaper v1.1.1 | U+06C0 HEH WITH YEH ABOVE is missing from the table, so the letter before it loses its joined form | fixed, merged 22 Dec 2026 via PR 18 |
| [25](25-tathabbut-targetless-phrase-rules.md) | FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts` | three phrase rules of ours hid ordinary sports commentary | fixed, merged 21 Dec 2026 via PR 32 |
| [22](22-alef-wasla-missing-from-table.md) | soimy/arabic-persian-reshaper v1.1.0 | U+0671 ALEF WASLA is missing from the table, so it is left unshaped and the letter before it loses its initial form | fixed, merged 20 Dec 2026 via PR 16, released in 1.1.1 on 20 Dec 2026 |
| [26](26-tathabbut-group-vocative-as-name.md) | FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts` | a crowd word after «يا» was read as the name of the person insulted | fixed, merged 22 Dec 2026 via PR 37 |
| [27](27-tathabbut-vocative-target-not-inferred.md) | FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts` | the word after «يا» was still a target, because the list only held nine | fixed, merged 23 Dec 2026 via PR 38 |
| [28](28-tathabbut-quoted-insult-hidden.md) | FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts` | text that quotes or explains an insult is hidden exactly like the insult | open, not filed: a product decision |

## How to read an entry

Each file has the same five sections: symptom, smallest failing case, root cause, fix, and the
upstream link with its state. The failing cases are self-contained: a code block you can paste
into `node`, `python3` or a `next build`, with the output that comes back and the output Unicode's
data files say should come back.

Expected values come from `UnicodeData.txt` (the single-code-point presentation-form
decompositions) and `DerivedJoiningType.txt`, not from another implementation's output. Where two
outputs are defensible, the case says so.

## How these were found

Two methods, and the honest result of both. Differential probing of mature cores — running one
implementation's output against another's across harfbuzz, fontTools and Babel — found nothing:
three bounded negatives. Taking a defect somebody had already reported and left unfixed, and
reproducing it, found a real one in under an hour. That is why this log is a list of reproduced
defects rather than a list of suspicions.

## The vectors these came from

The shaping entries were found by running
[arabic-shaping-conformance](https://github.com/muradpasha2003/arabic-shaping-conformance) — the
36 cases it had at the time, across 10 categories, with a runner that checks any implementation that
reads a line and writes a line — against libraries that were already in use. The bidi entries come from the same
repository's harness against Unicode's own `BidiCharacterTest.txt`.

## Checked, and clean

A defect log is only worth reading if the misses are in it too.

- **validator.js** — Arabic-Indic digits in its numeric validators: checked, no defect found.
- **MicroPython** — the surrogate-pair handling in its Unicode path: a real defect, but already
  claimed by an open pull request when it was checked, so it is not in this log.

## Scope

These are defects in the presentation-forms approach to Arabic shaping: joining, the U+FE70..U+FEFF
block, the mandatory lam-alef ligature, and one line of bidi. They do not apply to a stack that
shapes with HarfBuzz, which produces glyph ids from OpenType tables instead.

Passing the vectors is not a claim that an implementation is correct: bracket pairing (UAX #9 rule
N0) is outside them, and a library that passes every case can still reorder a bracket group wrongly.

## License

MIT for the text and the code blocks. The Unicode data files are Unicode's.
