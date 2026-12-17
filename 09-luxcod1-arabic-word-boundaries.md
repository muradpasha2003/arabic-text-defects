# 09 — luxcod1: ASCII word boundaries never match Arabic, so the profanity filter is a substring matcher

**Project** yasseralayub-cloud/luxcod1  
**State** withdrawn 16 Dec 2026

- [Pull request 1](https://github.com/yasseralayub-cloud/luxcod1/pull/1) — closed 16 Dec 2026, not merged: we withdrew it ourselves

## Symptom

Every blocked word is matched as a substring, because the boundary half of the pattern is dead code, so ordinary words are rejected and rewritten.

## Smallest failing case

```js
const { hasProfanity } = require('./profanity-filter.js');

hasProfanity('اتكلبش الراجل في القسم')   // true — كلبش, not كلب
hasProfanity('كلبشة')                     // true
hasProfanity('the whole class was quiet') // true — class contains ass
hasProfanity('hello there')               // true — hello contains hell
hasProfanity('assistant manager')         // true
```

`filterProfanity` rewrites them: "the whole class was quiet" comes back as "the whole cl*** was quiet".

## Root cause

Two things at once: in JavaScript \b is defined over [A-Za-z0-9_], so \bكلب\b can never match Arabic at all; and the |${word} fallback carries no boundaries, so it matches anywhere inside a longer word.

## Fix

One helper used by all three call sites: Unicode-aware boundaries with (?<!\p{L}) and (?!\p{L}), plus the Arabic article and prefix forms, instead of \b.

## Notes

The trade-off is measured in the pull request rather than asserted: 11 to 16 of 19 correct detections depending on the variant, with three named detections lost.

---

## بالعربي

**العَرَض** كل كلمة محظورة بتتطابق كجزء من كلمة، لأن نص الباوندري في الباترن كود ميت، فكلمات عادية بتترفض وبتتعدل.

**السبب** حاجتين مع بعض: \b في جافاسكريبت معرّفة على [A-Za-z0-9_] فمستحيل تطابق عربي، وفرع |${word} من غير باوندري فبيطابق في أي مكان.

**الإصلاح** هيلبر واحد للتلات مواضع: باوندريز واعية باليونيكود بـ(?<!\p{L}) و(?!\p{L})، مع صيغ أل والتعريف والبادئات.

**الحالة** اترجع ١٦ ديسمبر، من غير دمج، بس إحنا اللي قفلناه. المقايضة كانت مقاسة في الـPR: ١١ لـ١٦ صح من ١٩، مع خسارة تلات اكتشافات بالاسم.
