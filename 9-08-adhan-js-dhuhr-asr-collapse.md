# 08 — adhan-js: minute adjustments can collapse dhuhr and asr into the same minute

**Project** batoulapps/adhan-js  
**State** merged 16 Dec 2026, as pull request 251

- [Pull request 248](https://github.com/batoulapps/adhan-js/pull/248) — closed 15 Dec 2026, not merged: #250 removed the file it patched, so the guard was ported to 251
- [Pull request 251](https://github.com/batoulapps/adhan-js/pull/251) — merged 16 Dec 2026

## Symptom

The five-minute ordering guard runs before rounding and before a method's minute adjustments, so an adjustment can move one prayer into its neighbour and the schedule still reports itself valid.

## Smallest failing case

```ts
const params = CalculationMethod.MoonsightingCommittee();
params.polarCircleResolution = PolarCircleResolution.Unresolved;
const times = computePrayerTimesForDay(
  new Coordinates(66.5, 15.6),
  new Date(Date.UTC(2026, 11, 10, 12)),
  params,
);
// calculated: dhuhr 10:50:21Z, asr 10:55:29Z (5.13 min apart, guard passes)
// Moonsighting applies dhuhr: 5 -> 8 seconds apart, both round to 10:55:00Z
// result: isValid === true, two prayers in the same minute
```

## Root cause

The guard validates calculated times, but the caller receives adjusted and rounded ones. Rounding alone can move a time by up to 30 seconds.

## Fix

Apply the method adjustments and rounding first, then run the existing five-minute guard on the final values, so what it approves is what a caller receives.

## Notes

Walking every day of December at 66.5N with that method, five days come back valid with a dhuhr-to-asr gap below five minutes.

---

## بالعربي

**العَرَض** شرط الترتيب (٥ دقايق) بيشتغل قبل التقريب وقبل تعديلات الدقيقة بتاعة الطريقة، فتعديل ممكن يزحّق صلاة جوه اللي بعدها والجدول لسه بيقول إنه سليم.

**السبب** الشرط بيتحقق من القيم المحسوبة، لكن اللي بيوصل للمستخدم قيم معدّلة ومقرّبة، والتقريب لوحده بيحرك الوقت لحد ٣٠ ثانية.

**الإصلاح** التعديلات والتقريب يتعملوا الأول، وبعدين الشرط الحالي يشتغل على القيم النهائية.

**الحالة** مدمج ١٦ ديسمبر عبر PR ٢٥١. الـPR الأصلي (٢٤٨) اتقفل ١٥ ديسمبر لأن ٢٥٠ شال الملف اللي كان بيعدّله، فالشغل اتنقل لـ٢٥١.
