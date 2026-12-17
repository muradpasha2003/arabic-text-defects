# 13 — Mybott: a blocked Arabic word passes by changing one character

**Project** 1Dmar/Mybott  
**State** withdrawn 16 Dec 2026

- [Pull request 4](https://github.com/1Dmar/Mybott/pull/4) — closed 16 Dec 2026, not merged: we withdrew it ourselves, branch `fix/arabic-normalization`

## Symptom

The profanity check matches Arabic entries with a plain substring test, so a word that is on the
blocked list gets through by adding a diacritic, a tatweel, a zero-width mark, or by writing one
letter in a different form.

## Smallest failing case

```js
// containsBadWords, before this change
// message                                    before      after
// يا كلب                                      flagged     flagged
// يا كـــلب   (tatweel, U+0640)               passes      flagged
// يا كَلْب    (harakat)                        passes      flagged
// يا كل‌ب    (ZWNJ, U+200C)                   passes      flagged
// إباحي      (the list holds اباحي)            passes      flagged
// قحبه       (the list holds قحبة)             passes      flagged
```

## Root cause

```js
if (isArabic) {
  return lowerText.includes(word.toLowerCase());
}
```

`String.includes` compares code points. Arabic is written with optional harakat and tatweel, with
zero-width joiners and non-joiners, and with more than one letter form for the same sound, so each
of those is a different string to the comparison and one typed character walks the word past it.

## Fix

A `normalizeArabic` step that strips diacritics, tatweel and zero-width marks and unifies the letter
forms, applied to both the message and the list entry before comparison. It removes no characters
from the message, so it can only widen detection of words already on the list.

## Notes

Four of the six new tests fail on main and all six pass after the change. The repository's existing
17 test failures are identical on a clean main, so they are not caused by this branch.

---

## بالعربي

**العَرَض** الفلتر بيقارن النص حرف بحرف، فكلمة محظورة بتعدي بمجرد ما تضيف حركة أو تطويل أو صفر عرض، أو تكتب حرف بصيغة تانية.

**السبب** `includes` بيقارن الكودبوينتس، والعربي بيتكتب بحركات وتطويل وZWNJ وأشكال حروف مختلفة لنفس الصوت، فكل واحد منهم نص مختلف.

**الإصلاح** خطوة `normalizeArabic` بتشيل الحركات والتطويل وعلامات صفر العرض وتوحّد أشكال الحروف، وبتتطبق على الرسالة وعلى الكلمة في القائمة قبل المقارنة. مش بتشيل أي حرف من الرسالة، فبتوسّع الكشف لكلمات موجودة في القائمة أصلاً.

**الحالة** اترجع (PR ٤) ١٦ ديسمبر، من غير دمج، بس إحنا اللي قفلناه.
