# 18 — arabic-persian-reshaper: Farsi yeh comes out as a Farsi yeh that is not the final form

**Project** soimy/arabic-persian-reshaper v1.0.1
**State** fixed, merged 17 Dec 2026 via PR 14, merge commit 0631a3ec

- [Issue 12](https://github.com/soimy/arabic-persian-reshaper/issues/12) — open, records the defect
- [Pull request 14](https://github.com/soimy/arabic-persian-reshaper/pull/14) — merged 17 Dec 2026, commits `35f5282`, `6e351b1`, `b7830d4`, `4b658be`, `b20d17d`

## Symptom

`ArabicShaper.convertArabic` on a beh followed by U+06CC ARABIC LETTER FARSI YEH returns
`FE91 FEF0`: the beh's initial form, then a Farsi yeh that is **not** the final form. U+FBFD is the
Farsi yeh final form, and it is what the word needs.

## Smallest failing case

```js
const { ArabicShaper, PersianShaper } = require('arabic-persian-reshaper')

ArabicShaper.convertArabic('ب' + '\u06CC')   // FE91 FEF0
PersianShaper.convertArabic('ب' + '\u06CC')  // FE91 FBFD
```

Two shapers in the same package disagree about the same two characters, and the Persian one is
right. `\uFBFD` is the final form U+06CC takes when it joins to the letter before it.

## Root cause

The shaping table maps the final form of U+06CC to the wrong code point: the two presentation
forms for the Arabic yeh and the Farsi yeh were swapped by name, and the swap stopped being
necessary once the earlier fix in issue 12's sibling, [pull request 13](https://github.com/soimy/arabic-persian-reshaper/pull/13),
landed. The entry that remains points at FEF0, which is the Arabic yeh final form, so a Persian
word is shaped with an Arabic yeh.

## Fix

One table entry, in [pull request 14](https://github.com/soimy/arabic-persian-reshaper/pull/14),
commits `35f5282` and `6e351b1`. `PersianShaper` already returns the right code point, so the two
shapers agree once the table entry is corrected.

## Notes

The same package, the same version, and a third entry that comes down to one presentation-form
mapping: entries 01, 02 and 03 are the same class in the same repository. This one is the case
where the wrong answer is not obviously wrong, because `FEF0` is a valid yeh final form, just the
Arabic one; only a Persian reader sees that the letter is the wrong letter.

## Release

The fix is on `main` and in `arabic-persian-reshaper` 1.1.0, published to npm on 18 December 2026.
Anyone installing the package now gets the corrected output; 1.0.1, published in January 2020, was
the last release before it.

---

## بالعربي

**العَرَض** `ArabicShaper.convertArabic` على باء بعدها `U+06CC` (الياء الفارسية) بيرجّع `FE91 FEF0`: الباء بشكلها الابتدائي، وبعدها ياء مش الشكل النهائي. الشكل الصح هو `U+FBFD`.

**أصغر حالة** نفس الحرفين على `PersianShaper` في نفس الباكدج بيرجّع `FE91 FBFD`، يعني الشيبيرين بيتناقضوا في نفس المدخل، والفارسي هو الصح.

**السبب** جدول التشكيل بيربط الشكل النهائي لـ`U+06CC` بكودبوينت غلط: الشكلين بتاع الياء العربية والفارسية كانوا متبدّلين بالاسم، والتبديل ما بقاش له لازمة بعد ما PR ١٣ اتدمج، فالجدول فضل بيشاور على `FEF0` اللي هو الشكل النهائي للياء العربية.

**الإصلاح** سطر واحد في الجدول، في PR ١٤ (كوميتات `35f5282` و`6e351b1`).

**الحالة** اتصلّح واتدمج ١٧ ديسمبر عبر PR ١٤ (merge commit 0631a3ec)، واتنشر في 1.1.0 يوم ١٨ ديسمبر ٢٠٢٦، والبلاغ في issue ١٢.

**الإصدار** الإصلاح على `main` وفي `arabic-persian-reshaper` 1.1.0، اللي اتنشر على npm في ١٨ ديسمبر ٢٠٢٦. أي حد بيثبّت الباكدج دلوقتي بياخد المخرجات الصح؛ 1.0.1، اللي اتنشر في يناير ٢٠٢٠، كان آخر إصدار قبله.
