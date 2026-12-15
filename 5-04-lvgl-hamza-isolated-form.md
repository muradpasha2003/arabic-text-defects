# 04 — LVGL: U+0621 HAMZA never gets its isolated presentation form

**Project** lvgl/lvgl, master after #11074, LV_USE_ARABIC_PERSIAN_CHARS=1  
**State** open

- [Issue 11199](https://github.com/lvgl/lvgl/issues/11199) — open

## Symptom

HAMZA is passed through as the base code point, so a font built from the presentation forms block has no glyph for it and the letter draws as a missing-glyph box.

## Smallest failing case

```c
char out[32];
lv_text_ap_proc("\xD8\xB4\xD9\x8A\xD8\xA1", out);   /* شيء */
/* out: FEB7 FEF2 0621 - the last code point is the base letter, not U+FE80 */

lv_text_ap_proc("\xD8\xA1", out);                      /* ء */
/* out: 0621, expected FE80 */
```

## Root cause

HAMZA is joining type U and its only presentation form is the isolated one. The generated table entry for U+0621 is 0x0000, so no form is ever emitted, and the AP_JOIN_NONE branch copies the input unchanged.

## Fix

Emit the isolated form for a non-joining letter that has one, in the generator and in the AP_JOIN_NONE branch.

## Notes

Words ending in a standalone hamza are ordinary Arabic: شيء, مسؤول, بطء. Master after #11074 passes 30 of the 36 vectors; hamza is the only letter that fails.

---

## بالعربي

**العَرَض** الهمزة بتعدي زي ما هي، فالخط المبني من بلوك الـpresentation forms مفيهوش جليف ليها، فبتترسم مربع.

**السبب** الهمزة نوع وصلها U ومالهاش غير الشكل المنفصل، ومدخلها في الجدول 0x0000 فمفيش شكل بيطلع أصلاً.

**الإصلاح** يتطبع الشكل المنفصل لأي حرف غير موصّل ليه شكل، في المولّد وفي فرع AP_JOIN_NONE.

**الحالة** مفتوح. master بعد #11074 بيعدي ٣٠ من ٣٦، والهمزة هي الحرف الوحيد اللي بيفشل.
