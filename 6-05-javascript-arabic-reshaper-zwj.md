# 05 — Javascript-Arabic-Reshaper: ZWJ is not join-causing

**Project** louy/Javascript-Arabic-Reshaper  
**State** open

- [Issue 10](https://github.com/louy/Javascript-Arabic-Reshaper/issues/10) — open

## Symptom

A zero width joiner between two letters leaves both isolated, so a word written with an explicit joiner loses its joins.

## Smallest failing case

```js
// ب + ZWJ + ب
ArabicReshaper.convertArabic('\u0628\u200D\u0628');
// got:      FE8F 200D FE8F
// expected: FE91 200D FE90
```

## Root cause

The join table has no entry for U+200D, so the joiner is treated as a plain character that breaks the join instead of carrying it.

## Fix

Treat ZWJ as join-causing (type C). Dropping it from the output is also defensible as long as the letters join; leaving them isolated is not.

## Notes

convertArabic passes 29 of 36 vectors. The same gap shows up in three other reshaper packages, so it is worth checking the table's ancestry rather than this package alone.

---

## بالعربي

**العَرَض** الـZWJ بين حرفين بيسيبهم منفصلين، فالكلمة المكتوبة بچوينر صريح بتفقد وصلها.

**السبب** جدول الوصل مالوش مدخل لـU+200D، فبيتعامل معاه كأنه حرف عادي بيقطع الوصل.

**الإصلاح** الـZWJ يتعامل كـjoin-causing. حذفه من المخرجات مقبول كمان لو الحروف اتوصلت، إنما سيبها منفصلة مش مقبول.

**الحالة** مفتوح. المكتبة بتعدي ٢٩ من ٣٦، ونفس الفجوة موجودة في تلات مكتبات تانية.
