# 16 — fontTools: the UFO filename helpers consume the iterable they are checking against

**Project** fonttools/fonttools  
**State** closed on 15 Dec 2026, not planned: the maintainer ruled the annotation wrong, not the code

- [Issue 4303](https://github.com/fonttools/fonttools/issues/4303) — closed on 15 Dec 2026 as not planned, on the same ruling
- [Pull request 4540](https://github.com/fonttools/fonttools/pull/4540) — closed by justvanrossum on 15 Dec 2026

## Symptom

The helpers accept any iterable of existing names, but test each candidate with `name in existing`.
On a one-shot iterable that membership test consumes names, so a later candidate is compared against
a shorter collection and a filename that is already taken gets returned.

## Smallest failing case

```python
from fontTools.ufoLib.filenames import userNameToFileName

existing = ["a000000000000002.glif", "a000000000000001.glif", "a.glif"]

userNameToFileName("a", existing=existing, suffix=".glif")       # a000000000000003.glif
userNameToFileName("a", existing=iter(existing), suffix=".glif") # a000000000000001.glif
```

The second call returns a name that is already taken. Same fault in `handleClash1` and
`handleClash2`.

## Root cause

The parameter is annotated `Iterable[str]`, so lists, iterators and generators are all promised to
work. Each collision check consumes from the front of a one-shot iterator, which silently shortens
the set of names the next check sees.

## Fix

Materialise `existing` into a set once, before the first membership test, in each of the three
functions. Three lines in `Lib/fontTools/ufoLib/filenames.py`, 38 lines of tests.

## Notes

Six subtest failures on main, all pass with the patch. Full suite: 7436 passed, 236 skipped, 2
xfailed. The `handleClash2` case only breaks with the existing names in a particular order, and the
test is set up that way rather than left passing either way. Same repository as entry 15, a second
issue from the same reporter that had no pull request attached.

## Outcome

Closed by the maintainer, justvanrossum, on 15 Dec 2026, and the issue with it, as not planned. His
ruling, which is worth recording: the `existing` argument does not have to be an iterable, only
something that supports `__contains__`, so the `Iterable[str]` annotation was the thing that was
wrong, and the code was not. Another contributor's
[#4488](https://github.com/fonttools/fonttools/pull/4488), open since 3 Dec, did the identical
materialisation fix and was closed at the same time.

What stands: the annotation and the code disagree, and the test in the pull request was built on
the annotation. What does not stand: a defect in `ufoLib`. This entry stays in the log as a closed
one, because a log that only keeps its wins is worth less than one that records a wrong call.

---

## بالعربي

**العَرَض** الفانكشنز بتقبل أي iterable من الأسماء الموجودة، لكن بتختبر كل اسم بـ`name in existing`، وده بيستهلك الأسماء لو كان iterator، فالاسم اللي بعده بيتقارن بمجموعة أقصر واسم موجود بالفعل بيرجع.

**السبب** الباراميتر متعرّف كـ`Iterable[str]`، فالقوائم والـiterators والـgenerators كلهم مفروض يشتغلوا، وكل اختبار تصادم بياخد من أول الـiterator وبيقصرّ اللي بعده.

**الإصلاح** تحويل `existing` لـset مرة واحدة قبل أول اختبار، في التلات فانكشنز. ٣ سطور في filenames.py و٣٨ سطر تستات.

**الحالة** اتقفل في ١٥ ديسمبر (PR ٤٥٤٠) كـnot planned. حكم الـmaintainer: الباراميتر مش لازم يكون iterable، كفاية إنه يدعم __contains__، يعني الغلط في الأنوتيشن مش في الكود. والـissue ٤٣٠٣ اتقفلت بنفس السبب.
