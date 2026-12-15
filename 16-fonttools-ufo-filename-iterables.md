# 16 — fontTools: the UFO filename helpers consume the iterable they are checking against

**Project** fonttools/fonttools  
**State** open pull request

- [Issue 4303](https://github.com/fonttools/fonttools/issues/4303) — open since 14 Oct 2026, reported by xiehuanyi, no pull request attached
- [Pull request 4540](https://github.com/fonttools/fonttools/pull/4540) — open, awaiting review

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

---

## بالعربي

**العَرَض** الفانكشنز بتقبل أي iterable من الأسماء الموجودة، لكن بتختبر كل اسم بـ`name in existing`، وده بيستهلك الأسماء لو كان iterator، فالاسم اللي بعده بيتقارن بمجموعة أقصر واسم موجود بالفعل بيرجع.

**السبب** الباراميتر متعرّف كـ`Iterable[str]`، فالقوائم والـiterators والـgenerators كلهم مفروض يشتغلوا، وكل اختبار تصادم بياخد من أول الـiterator وبيقصرّ اللي بعده.

**الإصلاح** تحويل `existing` لـset مرة واحدة قبل أول اختبار، في التلات فانكشنز. ٣ سطور في filenames.py و٣٨ سطر تستات.

**الحالة** مفتوح (PR ٤٥٤٠)، مستني ريفيو، جنب #٤٥٣٩ في نفس الريبو. الـissue ٤٣٠٣ مفتوحة من ١٤ أكتوبر من غير PR.
