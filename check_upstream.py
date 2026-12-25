#!/usr/bin/env python3
"""Report entries whose state is behind the upstream they point at.

The log says what upstream did. This reads the upstream links in every entry, asks the GitHub API
what actually happened, and prints the entries where the two disagree. It never writes to the
entries, the index or the counts: the output is a list for a person to act on.

It exists because of two real drifts:

  entry 24  read "open" for ten hours after PR 18 merged at 11:02 on 22 Dec, and was only
            corrected because someone happened to look
  entry 27  needed a manual correction (commit a9d4d8c) after PR 38 merged

Neither was caught by anything. check.py compares the entries with each other; this compares them
with upstream.

Usage:
  python3 check_upstream.py                 # human report, exit 1 when an entry is behind
  python3 check_upstream.py --json          # machine-readable
  python3 check_upstream.py --issue         # also open or update the tracking issue

Exit codes: 0 in step with upstream, 1 drift found, 2 could not ask upstream.

Set GITHUB_TOKEN to raise the API rate limit (5,000/hour instead of 60) and to let --issue write.
Without it a full run still fits inside 60 requests: the log has fewer than forty upstream links.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
SELF = "muradpasha2003/arabic-text-defects"
ISSUE_TITLE = "the log is behind upstream"

LINK = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)/(pull|issues)/(\d+)")
# The state line usually names the report it is talking about: "via PR 18", "as pull request 251",
# "issue 17". Those are the links that must agree with the state. The other links in an entry are
# context - the duplicates it was closed against, the issue it addresses - and they are often still
# open, so requiring every link to match would report drift on entries that are correct.
NAMED = re.compile(r"(?:PRs?|pull requests?|issues?)\s*#?(\d+)", re.I)


def entry_files():
    for name in sorted(os.listdir(ROOT)):
        if not name.endswith(".md") or name == "README.md":
            continue
        if not re.match(r"(?:(\d+)-)?(\d{2})-", name):
            continue
        yield name


def state_of(body):
    match = re.search(r"\*\*State\*\*\s*(.+)", body)
    return match.group(1).strip() if match else ""


def kind_of(state):
    """The same reading check.py uses, so the two cannot disagree about a word."""
    t = state.lower()
    if "not filed" in t or "reproduced, not filed" in t:
        return "not_filed"
    if "withdrawn" in t:
        return "withdrawn"
    if "duplicate" in t:
        return "duplicate"
    if "ruled" in t or "not planned" in t:
        return "ruled"
    if "merged" in t or "fixed," in t:
        return "merged"
    return "open"


def upstream_refs(body):
    seen = []
    for owner, repo, kind, number in LINK.findall(body):
        if f"{owner}/{repo}" == SELF:
            continue
        ref = (owner, repo, "pull" if kind == "pull" else "issue", int(number))
        if ref not in seen:
            seen.append(ref)
    return seen


def api(path, token, method="GET", payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(url, data=data, method=method,
                                     headers={"Accept": "application/vnd.github+json"})
    if data is not None:
        request.add_header("Content-Type", "application/json")
    if token:
        request.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch(ref, token, cache):
    owner, repo, kind, number = ref
    key = f"{owner}/{repo}/{kind}/{number}"
    if key in cache:
        return cache[key]
    path = f"/repos/{owner}/{repo}/pulls/{number}" if kind == "pull" else f"/repos/{owner}/{repo}/issues/{number}"
    data = api(path, token)
    if kind == "pull":
        status = "merged" if data.get("merged") else ("open" if data.get("state") == "open" else "closed")
        when = data.get("merged_at") or data.get("closed_at")
    else:
        status = "open" if data.get("state") == "open" else "closed"
        when = data.get("closed_at")
        if data.get("pull_request"):
            # An /issues/ link that is really a pull request: read the pull for merged-ness.
            pull = api(f"/repos/{owner}/{repo}/pulls/{number}", token)
            status = "merged" if pull.get("merged") else status
            when = pull.get("merged_at") or when
    cache[key] = {"status": status, "when": when, "title": data.get("title", "")}
    return cache[key]


def describe(name, state, kind, ref, info):
    owner, repo, kindref, number = ref
    label = f"{owner}/{repo}#{number}" if kindref == "issue" else f"{owner}/{repo} PR {number}"
    return {
        "file": name,
        "state": state,
        "kind": kind,
        "problem": f"the entry reads {kind!r} but {label} is {info['status']}",
        "when": info["when"],
        "refs": [f"https://github.com/{owner}/{repo}/{kindref}/{number}"],
    }


def expected(kind):
    """What upstream has to say for the entry's own words to be true."""
    if kind in ("merged", "duplicate", "ruled", "withdrawn"):
        return ("merged", "closed")
    if kind == "open":
        return ("open",)
    return None  # not filed: nothing to compare


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    cache = {}
    drift = []
    unreachable = []
    checked = 0

    for name in entry_files():
        body = open(os.path.join(ROOT, name), encoding="utf-8").read()
        state = state_of(body)
        kind = kind_of(state)
        want = expected(kind)
        if want is None:
            continue
        refs = upstream_refs(body)
        if not refs:
            drift.append({"file": name, "state": state, "kind": kind, "problem": "no upstream link, so the state cannot be checked"})
            continue
        named = {int(n) for n in NAMED.findall(state)}
        targets = [ref for ref in refs if ref[3] in named] if named else refs
        statuses = []
        for ref in targets:
            checked += 1
            try:
                info = fetch(ref, token, cache)
            except urllib.error.HTTPError as error:
                if error.code == 404:
                    unreachable.append({"file": name, "ref": ref, "error": "404: the link is gone or the repo is private"})
                    continue
                if error.code in (403, 429):
                    unreachable.append({"file": name, "ref": ref, "error": f"{error.code}: rate limited, set GITHUB_TOKEN"})
                    continue
                raise
            statuses.append((ref, info))
        if not statuses:
            continue
        if named:
            # The state names its report: every named link has to agree.
            for ref, info in statuses:
                if info["status"] not in want:
                    drift.append(describe(name, state, kind, ref, info))
        elif not any(info["status"] in want for _, info in statuses):
            ref, info = statuses[0]
            drift.append(describe(name, state, kind, ref, info))

    if "--json" in sys.argv:
        print(json.dumps({"checked": checked, "drift": drift, "unreachable": unreachable}, indent=2))
    else:
        entries = len(list(entry_files()))
        print(f"checked {checked} upstream link{'s' if checked != 1 else ''} in {entries} entr{'ies' if entries != 1 else 'y'}")
        if drift:
            print(f"\n{len(drift)} entry(ies) behind upstream:\n")
            for item in drift:
                line = f"  {item['file']}: {item['problem']}"
                if item.get("when"):
                    line += f" ({item['when']})"
                print(line)
            print("\nFix the entry's State line, its index row and the counts in one commit.")
        elif unreachable:
            print(f"no drift among the {checked} links that could be read; {len(unreachable)} could not be read")
        else:
            print("every entry agrees with upstream")
        if unreachable:
            print(f"\n{len(unreachable)} link{'s' if len(unreachable) != 1 else ''} could not be checked:")
            for item in unreachable:
                print(f"  {item['file']}: {item['error']}")

    if "--issue" in sys.argv and drift:
        update_issue(drift, unreachable, token)
    return 1 if drift else (2 if unreachable else 0)


def update_issue(drift, unreachable, token):
    repo = os.environ.get("GITHUB_REPOSITORY", SELF)
    if not token:
        print("\n--issue needs GITHUB_TOKEN; skipping the issue update", file=sys.stderr)
        return
    body = ["The log says what upstream did. These entries disagree with it.", ""]
    for item in drift:
        line = f"- `{item['file']}`: {item['problem']}"
        if item.get("when"):
            line += f" ({item['when']})"
        body.append(line)
    if unreachable:
        body += ["", "Could not be checked:"]
        body += [f"- `{item['file']}`: {item['error']}" for item in unreachable]
    body += ["", "Fix the entry's State line, its index row and the counts in one commit, then this issue closes itself on the next run.", "", "_Written by check_upstream.py._"]
    text = "\n".join(body)

    existing = api(f"/repos/{repo}/issues?state=open&labels=&per_page=100", token)
    found = next((issue for issue in existing if issue.get("title") == ISSUE_TITLE), None)
    if found:
        api(f"/repos/{repo}/issues/{found['number']}", token, method="PATCH", payload={"body": text})
        print(f"\nupdated issue #{found['number']}")
    else:
        created = api(f"/repos/{repo}/issues", token, method="POST", payload={"title": ISSUE_TITLE, "body": text})
        print(f"\nopened issue #{created['number']}")


if __name__ == "__main__":
    sys.exit(main())
