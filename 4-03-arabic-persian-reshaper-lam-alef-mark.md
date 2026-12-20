# 03 — arabic-persian-reshaper: a mark between lam and alef is dropped and the alef is drawn twice

**Project** soimy/arabic-persian-reshaper v1.0.1  
**State** fixed, merged 17 Dec 2026 via PR 14, merge commit 0631a3ec

- [Issue 12](https://github.com/soimy/arabic-persian-reshaper/issues/12) — open
- [Pull request 14](https://github.com/soimy/arabic-persian-reshaper/pull/14) — merged 17 Dec 2026, merge commit `0631a3ec`

## Symptom

The lam-alef ligature forms correctly, but the fatha between the two letters disappears and a separate final alef is emitted beside the ligature.

## Smallest failing case

```js
// لَا  (lam + fatha + alef)
ArabicShaper.convertArabic('\u0644\u064E\u0627');
// got:      FEFB FE8E
// expected: FEFB 064E
```

## Root cause

The mark is transparent for joining (type T), so it does not block the ligature, but the code that emits the ligature then treats the alef as a separate letter as well.

## Fix

Emit the marks that sat between the pair after the ligature, and consume the alef with it.

## Release

The fix is on `main` and in `arabic-persian-reshaper` 1.1.0, published to npm on 18 December 2026.
Anyone installing the package now gets the corrected output; 1.0.1, published in January 2020, was
the last release before it.

---

## بالعربي

**العَرَض** الليجامنت بتتكوّن صح، لكن الفتحة اللي بين اللام والألف بتضيع، وألف زيادة بتطلع جنب الليجامنت.

**السبب** الحركة شفافة في الوصل (نوع T) فمش بتمنع الليجامنت، لكن الكود بيرمي الليجامنت وبيعامل الألف كأنها حرف لوحده كمان.

**الإصلاح** الحركات اللي كانت بين الحرفين تتطبع بعد الليجامنت، والألف تتاكل معاه.

**الحالة** اتصلّح واتدمج ١٧ ديسمبر عبر PR ١٤ (merge commit 0631a3ec)، واتنشر في 1.1.0 يوم ١٨ ديسمبر ٢٠٢٦.

**الإصدار** الإصلاح على `main` وفي `arabic-persian-reshaper` 1.1.0، اللي اتنشر على npm في ١٨ ديسمبر ٢٠٢٦. أي حد بيثبّت الباكدج دلوقتي بياخد المخرجات الصح؛ 1.0.1، اللي اتنشر في يناير ٢٠٢٠، كان آخر إصدار قبله.
