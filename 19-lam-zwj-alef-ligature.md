# 19 — arabic-persian-reshaper: a ZWJ between lam and alef falls through the ligature branch

**Project** soimy/arabic-persian-reshaper v1.0.1
**State** fixed, merged 17 Dec 2026 via PR 14, merge commit 0631a3ec

- [Issue 12](https://github.com/soimy/arabic-persian-reshaper/issues/12) — open, records the family of defects
- [Pull request 14](https://github.com/soimy/arabic-persian-reshaper/pull/14) — merged 17 Dec 2026, commits `b7830d4`, `4b658be`, `b20d17d`

## Symptom

A lam, a zero-width joiner, then an alef comes back as `FEDD 200D FE8D`: the lam in its medial form
and the alef in its isolated form. The joiner is still there, but neither letter takes the form the
joiner asks for. The pair should be `FEDF 200D FE8E` — lam final, alef final — because the ZWJ joins
both sides.

## Smallest failing case

```js
const { ArabicShaper } = require('arabic-persian-reshaper') // 1.0.1, before the merge

ArabicShaper.convertArabic('\u0644\u200D\u0627')  // FEDD 200D FE8D
ArabicShaper.convertArabic('\u0644\u0627')        // FEFB  (correct: the mandatory ligature)
```

Measured on the published package and on the commit before the merge, `0631a3e^`; both give
`FEDD 200D FE8D`. After the merge the first line returns `FEDF 200D FE8E`, and the second still
returns `FEFB`.

## Root cause

The scan already records whether the next character is a joiner, but the branch that handles the
lam-alef pair never consulted it. So a ZWJ in the middle of the pair was treated as part of the
ligature candidate rather than as a joiner, and both letters were shaped as if nothing joined them.

## Fix

The lam-alef ligature branch now checks the recorded joiner flag before taking the ligature, in both
the Arabic and the Persian tables, with tests for the ZWJ cases on both sides. Three commits in
[pull request 14](https://github.com/soimy/arabic-persian-reshaper/pull/14), merged 17 Dec 2026 as
`0631a3ec`.

## Notes

Same package, same pull request, same root area as entries 02, 03 and 18: the shaping tables decide
letter forms from a scan that records more than the tables consult. That is why four entries came out
of one repository and one review.

The value this defect was first described with, `FEFB 200D`, is the ligature followed by a joiner;
the code did not produce that. The measurement above is what the package actually returns.

## Release

The fix is on `main` and in `arabic-persian-reshaper` 1.1.0, published to npm on 18 December 2026.
Anyone installing the package now gets the corrected output; 1.0.1, published in January 2020, was
the last release before it.

---

## بالعربي

**العَرَض** لام + ZWJ + ألف بيرجعوا `FEDD 200D FE8D`: اللام بشكلها الأوسط والألف معزولة، مع إن الـZWJ موجود. المفروض `FEDF 200D FE8E`، لأن الـjoiner بيوصل الناحيتين.

**أصغر حالة** `ArabicShaper.convertArabic('\u0644\u200D\u0627')` على 1.0.1 وعلى الكوميت اللي قبل الدمج: الاتنين بيرجّعوا `FEDD 200D FE8D`. وبعد الدمج بقى بيرجّع `FEDF 200D FE8E`، واللام-ألف من غير ZWJ لسه بترجّع `FEFB` (الليجاتشر الصح).

**السبب** السكان بيسجّل إن الحرف اللي بعده joiner، بس فرع اللام-ألف ما كانش بيبص على العلم ده، فالـZWJ في وسط الزوج اتعامل كإنه جزء من الليجاتشر مش joiner.

**الإصلاح** الفرع بقى يفحص العلم قبل ما ياخد الليجاتشر، في الجدولين العربي والفارسي، مع تستات للحالتين. تلات كوميتات في PR ١٤، واتدمج ١٧ ديسمبر (`0631a3ec`).

**الحالة** اتصلّح واتدمج ١٧ ديسمبر عبر PR ١٤، واتنشر في 1.1.0 يوم ١٨ ديسمبر ٢٠٢٦.

**الإصدار** الإصلاح على `main` وفي `arabic-persian-reshaper` 1.1.0، اللي اتنشر على npm في ١٨ ديسمبر ٢٠٢٦. أي حد بيثبّت الباكدج دلوقتي بياخد المخرجات الصح؛ 1.0.1، اللي اتنشر في يناير ٢٠٢٠، كان آخر إصدار قبله.
