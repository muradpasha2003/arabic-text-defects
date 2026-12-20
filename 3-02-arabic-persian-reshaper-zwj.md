# 02 — arabic-persian-reshaper: ZWJ does not join

**Project** soimy/arabic-persian-reshaper v1.0.1  
**State** fixed, merged 17 Dec 2026 via PR 14, merge commit 0631a3ec

- [Issue 12](https://github.com/soimy/arabic-persian-reshaper/issues/12) — open
- [Pull request 14](https://github.com/soimy/arabic-persian-reshaper/pull/14) — merged 17 Dec 2026, merge commit `0631a3ec`

## Symptom

U+200D ZERO WIDTH JOINER is join-causing, but a joiner between two letters leaves both in their isolated forms.

## Smallest failing case

```js
// ب + ZWJ + ب
ArabicShaper.convertArabic('\u0628\u200D\u0628');
// got:      FE8F 200D FE8F   (both behs isolated)
// expected: FE91 200D FE90   (initial, final)
```

## Root cause

The joining table carries Arabic-range code points only, so a format character with joining type C is treated as a non-joiner.

## Fix

A join-causing format character needs its own table entry, so the letters either side take their joined forms and the ZWJ itself stays in the output.

## Notes

A trailing ZWJ behaves the same way: 0628 200D comes back FE8F 200D instead of FE91 200D.

## Release

The fix is on `main` and in `arabic-persian-reshaper` 1.1.0, published to npm on 18 December 2026.
Anyone installing the package now gets the corrected output; 1.0.1, published in January 2020, was
the last release before it.

---

## بالعربي

**العَرَض** الـZWJ (U+200D) المفروض بيوصّل الحروف، لكن الحرفين على جنبيه بيفضلوا منفصلين.

**السبب** جدول الوصل فيه نطاق العربي بس، فحرف فورمات نوعه C بيتعامل كأنه مش موصّل.

**الإصلاح** الـZWJ يبقى ليه مدخل في الجدول، والحروف حواليه تاخد أشكالها المتصلة وهو يفضل في المخرجات.

**الحالة** اتصلّح واتدمج ١٧ ديسمبر عبر PR ١٤ (merge commit 0631a3ec)، واتنشر في 1.1.0 يوم ١٨ ديسمبر ٢٠٢٦.

**الإصدار** الإصلاح على `main` وفي `arabic-persian-reshaper` 1.1.0، اللي اتنشر على npm في ١٨ ديسمبر ٢٠٢٦. أي حد بيثبّت الباكدج دلوقتي بياخد المخرجات الصح؛ 1.0.1، اللي اتنشر في يناير ٢٠٢٠، كان آخر إصدار قبله.
