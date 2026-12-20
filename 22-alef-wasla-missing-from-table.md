# 22 — arabic-persian-reshaper: U+0671 ALEF WASLA is missing from the table, so it and the letter before it are drawn wrong

**Project** soimy/arabic-persian-reshaper v1.1.0
**State** fixed, merged 20 Dec 2026 via PR 16, released in 1.1.1 on 20 Dec 2026

- [Issue 15](https://github.com/soimy/arabic-persian-reshaper/issues/15) — the reproduction, closed by the fix
- [Pull request 16](https://github.com/soimy/arabic-persian-reshaper/pull/16) — merged 20 Dec 2026, merge commit `a2fe8913`

## Symptom

An alef wasla comes back as itself instead of its presentation form, and the letter before it is
drawn isolated instead of joined. So `بٱ` renders as a disconnected beh followed by a bare code
point, in text that a presentation-forms renderer is supposed to be able to draw.

## Smallest failing case

```js
const { ArabicShaper } = require('arabic-persian-reshaper') // 1.1.0, before the merge

ArabicShaper.convertArabic('\u0671')        // 0671        expected FB50
ArabicShaper.convertArabic('\u0628\u0671')  // FE8F 0671   expected FE91 FB51
```

`UnicodeData.txt` gives `FB50;<isolated> 0671` and `FB51;<final> 0671`, and `DerivedJoiningType.txt`
lists `0671..0673 ; R`, so a letter before it joins and the alef wasla takes its final form. The
Python `arabic-reshaper` 3.1.0 returns `FB50` and `FE91 FB51` for the same two inputs. After the fix
both lines return the expected values, and `convertArabicBack('FB50 FB51')` gives `0671 0671`.

## Root cause

`0x0671` was not in the `letters` table in `shaper.js`. An unmapped character is passed through
unchanged, which is documented, but joining is decided by whether the next letter has a final form,
so an unknown letter also broke the form of the letter before it. That second half is what made this
visible: the alef wasla alone would only look unshaped, but the letter before it looked disconnected.

## Fix

One row in the shared table, `[0x0671, 0xFB50, 0xFB51], // Alef wasla`, plus the matching line in
`charset.arabic.txt` and a test covering both shapers and the round trip. Written by the maintainer
in [pull request 16](https://github.com/soimy/arabic-persian-reshaper/pull/16), merged 20 Dec 2026 as
`a2fe8913`, published as 1.1.1 at 17:36Z the same day.

## Notes

Found by differential testing the release rather than by reading it: every pair of the 42 letters
the table maps, each pair also with a fatha and with ZWJ and ZWNJ between them, 7,396 cases, compared
against a reference shaper that passes all 37 conformance vectors. 195 cases disagreed and every one
of them was this letter; 3,324 random Arabic and Persian strings disagreed on nothing.

## Release

The fix is in `arabic-persian-reshaper` 1.1.1, published to npm on 20 December 2026. 1.1.0, published
two days earlier, carries the defect.

---

## بالعربي

**العَرَض** ألف الوصل (U+0671) بترجع زي ما هي بدل شكلها التقديمي، والحرف اللي قبلها بيطلع منفصل بدل متصل. يعني `بٱ` بتترسم باء منفصلة وبعدها كودبوينت خام.

**أصغر حالة** `convertArabic('\u0671')` بترجّع `0671` والمفروض `FB50`، و`convertArabic('\u0628\u0671')` بترجّع `FE8F 0671` والمفروض `FE91 FB51`. المصدر: `UnicodeData.txt` بيدي `FB50` معزول و`FB51` نهائي لـ`0671`، و`DerivedJoiningType.txt` بيحط `0671` نوعه R، ومكتبة `arabic-reshaper` في بايثون بترجّع نفس القيم المتوقعة.

**السبب** الحرف مش موجود في جدول `letters` في `shaper.js`. الحرف غير المعروف بيعدي زي ما هو، وده موثّق، لكن قرار الوصل بيعتمد على إن الحرف اللي بعده له شكل نهائي، فالحرف المجهول كمان بيكسر شكل اللي قبله.

**الإصلاح** سطر واحد `[0x0671, 0xFB50, 0xFB51]` في الجدول المشترك، مع سطر في `charset.arabic.txt` وتست بيغطي الشيبيرين والـround trip. كتبه المشرف في PR ١٦، واتدمج في ٢٠ ديسمبر (`a2fe8913`) واتنشر في 1.1.1 نفس اليوم.

**الإصدار** الإصلاح في 1.1.1 اللي اتنشر على npm في ٢٠ ديسمبر ٢٠٢٦؛ 1.1.0 اللي قبله بيحمل العيب.

**الحالة** اتصلّح واتدمج ٢٠ ديسمبر عبر PR ١٦، واتنشر في 1.1.1 يوم ٢٠ ديسمبر ٢٠٢٦.
