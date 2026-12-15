# 12 — Tathabbut: nothing in the suite held the Arabic word boundaries in place

**Project** FekyBaz/Tathabbut  
**State** merged 15 Dec 2026, test-only

- [Pull request 14](https://github.com/FekyBaz/Tathabbut/pull/14) — merged 15 Dec 2026

## Symptom

The engine uses (?<!\p{L}) and (?!\p{L}) so a blocked word is not matched inside a longer word, but deleting all 57 boundary assertions left every one of the 638 tests green.

## Smallest failing case

```
# delete the 57 boundary assertions from policy.ts (24 lookbehinds, 33 lookaheads)
npm test    # 638 tests, all green
```

## Root cause

The behaviour was correct and untested. A test suite that cannot fail on the property it depends on will not keep it.

## Fix

A test-only change that pins the property: كلبش, المكلبش, كلبشة, كلابش, خوليو, classic, pass, assassin, oxymoron, idiotic stay untouched, while the bare blocked word is still caught.

## Notes

Same root as entry 09: \b is ASCII-only in JavaScript, and the fallback pattern that usually replaces it silently turns a rule into substring matching.

---

## بالعربي

**العَرَض** المحرك بيستخدم (?<!\p{L}) و(?!\p{L}) فالكلمة المحظورة مش بتتمطق جوه كلمة أطول، لكن مسح ٥٧ تأكيد باوندري ساب الـ٦٣٨ تست كلهم خضر.

**السبب** السلوك صح ومش متغطي بتست. سويت مش قادرة تفشل على الخاصية اللي بتعتمد عليها مش هتحافظ عليها.

**الإصلاح** تغيير تستات بس بيثبّت الخاصية: كلبش، المكلبش، كلبشة، كلابش، خوليو، classic، pass، assassin، oxymoron، idiotic تفضل زي ما هي، والكلمة لوحدها لسه بتتمسك.

**الحالة** مدمج ١٥ ديسمبر ٢٠٢٦ (PR ١٤)، تستات بس.
