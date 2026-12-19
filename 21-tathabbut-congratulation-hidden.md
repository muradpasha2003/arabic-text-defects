# 21 — Tathabbut: congratulating someone was hidden as profanity

**Project** FekyBaz/Tathabbut, `extension/src/policy.ts`
**State** fixed, merged 18 Dec 2026 via PR 25, merge commit 10e115f0

- [Pull request 25](https://github.com/FekyBaz/Tathabbut/pull/25) — merged 18 Dec 2026, from the `muradpasha2003` fork, commit `bff5ffc`

## Symptom

An ordinary feed comment congratulating someone was hidden as
`harassment.ar-eg-severe-profanity`, and the same comment was flagged by the API.

```
"بهنيك عليه يا محمد رمضان"   HIDE
"هنيك عليه"                  HIDE
"نهنيك بالنجاح"              allowed
"هنيالك يا بطل"              allowed
```

## Smallest failing case

`decidePolicy(classifyLocally("بهنيك عليه"), DEFAULT_SETTINGS).action` returned `HIDE`
with rule id `harassment.ar-eg-severe-profanity`.

## Root cause

The severe-profanity token list carries «هنيك» for the future "I will fuck you", and
the pattern allows an Arabic prefix in front of every token. «بهنيك» is the present
form of «هنّى» — "I congratulate you" — and it is literally ب + هنيك, so the profanity
token matched inside a congratulation. Congratulation is one of the most common things
written under a success post in Egyptian Arabic, so this fired on ordinary comments.

## Fix

`AR_CONGRATULATION` in `policy.ts` matches the forms that carry تهنئة and replaces them
with a neutral word before the harassment rules run: the present forms
«بهنيك / بنهنيك / نهنيك / هنهنيك», and «هنيك» followed by the congratulation
prepositions على / عليه / عليها / عليهم / بـ. Merged as `10e115f0`.

- new tests: 17 cases, 5 of them fail on the code before the fix
- full suite: 780 passed before, 798 after
- corpora unchanged: 544 labelled items (81/81 HIDE caught, 313/463 non-HIDE allowed)
  and 243 benign sentences with 0 hidden
- the profanity forms still hide: «هنيك», «هنيكك», «انت نيك», «كسمك», «انت عرص»,
  and a comment that congratulates and also insults («بهنيك عليه يا كلب»)

---

## بالعربي

**العَرَض** كومنت تهنئة عادي اتخفي كـ`harassment.ar-eg-severe-profanity`، والـAPI كمان كان بيصنّفه. «بهنيك عليه» و«هنيك عليه» بيتخفوا، و«نهنيك بالنجاح» و«هنيالك يا بطل» بيعدّوا.

**السبب** قايمة الشتايم فيها «هنيك» بمعنى «هنيكك»، والباترن بيسمح بحرف جرّ قبل كل توكن. و«بهنيك» هي المضارع من «هنّى» — يعني ب + هنيك بالحرف — فالتوكن طابق جوّه تهنئة. والتهنئة من أكتر الحاجات اللي بتتكتب تحت بوست نجاح بالمصري.

**الإصلاح** `AR_CONGRATULATION` بيمسك صيغ التهنئة (بهنيك/بنهنيك/نهنيك/هنهنيك، و«هنيك» اللي بعدها على/عليه/عليها/عليهم/بالـ) وبيستبدلها بكلمة محايدة قبل ما القواعد تشتغل. اتدمج في `10e115f0`.

**الحالة** اتصلّح واتدمج ١٨ ديسمبر عبر PR ٢٥.
