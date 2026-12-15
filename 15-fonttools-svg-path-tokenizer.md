# 15 — fontTools: the SVG path tokenizer splits valid numbers and rejects newlines between arc flags

**Project** fonttools/fonttools  
**State** closed as a duplicate on 15 Dec 2026; the issue it addresses is still open

- [Issue 4301](https://github.com/fonttools/fonttools/issues/4301) — open since 14 Oct 2026, reported by xiehuanyi, no pull request attached to it
- [Pull request 4539](https://github.com/fonttools/fonttools/pull/4539) — closed on 15 Dec 2026 as a duplicate of [#4491](https://github.com/fonttools/fonttools/pull/4491) and [#4483](https://github.com/fonttools/fonttools/pull/4483), both open

## Symptom

The tokenizer uses a CSS number pattern and a separator set of comma, space and tab, so valid SVG
1.1 path data is parsed wrong three ways: leading zeros split one number into several, numbers with
an empty fractional part raise on conversion, and a newline between arc flags raises.

## Smallest failing case

```python
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib import parse_path

pen = RecordingPen()
parse_path("M 01 02 L 003 004", pen)
# expected: moveTo((1, 2)), lineTo((3, 4))
# got:      five operations, because the leading zeros split into separate coordinates

parse_path("M 1.e2 0 L 2.e2 0", pen)
parse_path("M -6.e-5 0 L 1 1", pen)
# ValueError: could not convert string to float

parse_path("M 0 0 A 5 5 0 0\n1 10 10", pen)
# ValueError: Invalid arc command
```

## Root cause

The SVG 1.1 path grammar allows leading zeros, a trailing dot before an exponent, and any SVG
whitespace (including CR and LF) between arguments. The tokenizer was written against a CSS number
pattern and a separator class of `,`, space and tab, so it disagrees with the grammar it claims to
implement in three places at once.

## Fix

Two lines of regex: the grammar's own number production, and `\r` and `\n` added to the separator
class. Eight lines changed in `Lib/fontTools/svgLib/path/parser.py`, 89 lines of tests added.

## Notes

The new tests fail on main with ten failures and pass with the patch. Full suite: 7433 passed, 236
skipped, 2 xfailed. The issue had been open for two months with no pull request attached.

## Outcome

Closed by us on 15 Dec 2026, a few hours after it was opened. Two other pull requests already do
this work: [#4491](https://github.com/fonttools/fonttools/pull/4491), which tokenises path numbers
per the SVG grammar, opened 4 Dec, and
[#4483](https://github.com/fonttools/fonttools/pull/4483), which accepts all SVG whitespace between
arc arguments, opened 2 Dec. Both are open. Filing over them would have split the maintainers'
attention across three patches for one defect, so the pull request was withdrawn and left in the
record rather than deleted.

Issue #4301 stays open, because the defect is real and unfixed on main: the two open pull requests
are the ones that fix it.

---

## بالعربي

**العَرَض** التوكنيزر بيستخدم باترن رقم من CSS ومجموعة فواصل فيها فاصلة ومسافة وتاب بس، فمسار SVG 1.1 صحيح بيتقرا غلط بتلات طرق: الأصفار اللي في الأول بتقسّم الرقم، والرقم اللي الجزء العشري بتاعه فاضي بيرمي خطأ في التحويل، والسطر الجديد بين فلاجز القوس بيرمي خطأ.

**السبب** جرامر SVG 1.1 بيسمح بالأصفار اللي في الأول، وبنقطة قبل الأس، وأي whitespace بين الأرجومنتس — والتوكنيزر اتكتب على باترن CSS، فبيخالف الجرامر اللي بيقول إنه بينفذه في تلات مواضع.

**الإصلاح** سطرين ريجيكس: إنتاج الرقم من الجرامر نفسه، وإضافة \r و\n لمجموعة الفواصل. ٨ سطور في parser.py و٨٩ سطر تستات.

**الحالة** اتقفل كـduplicate في ١٥ ديسمبر (PR ٤٥٣٩)، لأن PR ٤٤٩١ و٤٤٨٣ بيعملوا نفس الإصلاح ولسه مفتوحين. الـissue ٤٣٠١ لسه مفتوحة لأن العيب موجود فعلًا على main.
