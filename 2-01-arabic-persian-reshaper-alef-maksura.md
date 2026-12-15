# 01 — arabic-persian-reshaper: alef maksura maps to a Uighur ligature code point

**Project** soimy/arabic-persian-reshaper v1.0.1  
**State** fixed, merged 14 Dec 2026

- [Issue 12](https://github.com/soimy/arabic-persian-reshaper/issues/12) — open, two of three defects still unfixed
- [Pull request 13](https://github.com/soimy/arabic-persian-reshaper/pull/13) — merged 14 Dec 2026, merge commit ef8b4df

## Symptom

The final form of U+0649 ALEF MAKSURA is the Uighur ligature U+FBFD, so a word ending in alef maksura gets a glyph that belongs to a different letter.

## Smallest failing case

```js
const ArabicShaper = require('arabic-persian-reshaper');
// بى
ArabicShaper.convertArabic('\u0628\u0649');
// got:      FE91 FBFD
// expected: FE91 FEF0
```

## Root cause

U+FBFD is not a final form at all: it is ARABIC LIGATURE UIGHUR KIRGHIZ YEH WITH HAMZA ABOVE WITH ALEF MAKSURA ISOLATED FORM. The same table already carried U+FEF0 for YEH Farsi four lines below; ALEF MAKSURA was left behind.

## Fix

One line: the table entry for 0x0649 takes 0xFEF0 as its final form. Nothing else changes.

## Notes

This was the first change to that repository since January 2020.

---

## بالعربي

**العَرَض** آخر شكل للألف المقصورة (U+0649) بيطلع U+FBFD، وده مش شكل نهائي أصلاً — ده ليجامنت أويغوري، فالكلمة اللي بتخلص بألف مقصورة بتاخد جليف حرف تاني.

**السبب** الجدول كان فيه U+FEF0 لحرف الياء الفارسية اللي فوقه بأربع سطور، والألف المقصورة اتنسيت على القيمة الغلط.

**الإصلاح** سطر واحد: القيمة النهائية للحرف بقت U+FEF0.

**الحالة** مدمج في ١٤ ديسمبر ٢٠٢٦، وأول تغيير في الريبو من يناير ٢٠٢٠. العيبين التانيين في نفس الـissue لسه مفتوحين.
