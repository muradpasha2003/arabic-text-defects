# 24 — arabic-persian-reshaper: U+06C0 HEH WITH YEH ABOVE is missing from the table, so it and the letter before it are drawn wrong

**Project** soimy/arabic-persian-reshaper v1.1.1
**State** fixed, merged 22 Dec 2026 via PR 18, merge commit 4b26337. Not in a release yet: npm and the
GitHub release are still 1.1.1 from 20 Dec.

- [Issue 17](https://github.com/soimy/arabic-persian-reshaper/issues/17) — the reproduction and the one-row fix, closed as completed 22 Dec 2026
- [Pull request 18](https://github.com/soimy/arabic-persian-reshaper/pull/18) — the fix, merged 22 Dec 2026

## Symptom

A heh with yeh above comes back as itself instead of its presentation form, and the letter before it
is drawn in the wrong joining form. So `بۀ` renders as a disconnected beh followed by a bare code
point, and the Persian word `خانۀ` ends in a raw `06C0` where the heh before it should be medial and
the last letter final.

## Smallest failing case

```js
const { ArabicShaper, PersianShaper } = require('arabic-persian-reshaper') // 1.1.1

ArabicShaper.convertArabic('\u06C0')        // 06C0        expected FBA4
ArabicShaper.convertArabic('\u0628\u06C0')  // FE8F 06C0   expected FE91 FBA5
ArabicShaper.convertArabic('\u062E\u0627\u0646\u0647\u06C0')
                                            // FEA7 FE8E FEE7 FEEA 06C0
                                            // expected FEA7 FE8E FEE7 FEEC FBA5
```

`UnicodeData.txt` gives `FBA4;<isolated> 06C0` and `FBA5;<final> 06C0`, and `DerivedJoiningType.txt`
lists `06C0 ; R`, so a letter before it joins and the letter itself takes its final form. The Python
`arabic-reshaper` 3.1.0 returns `FBA4` and `FE91 FBA5` for the first two inputs.

## Root cause

`0x06C0` is not in the `letters` table in `shaper.js`, the same defect as entry 22 one letter over. An
unmapped character is passed through unchanged, which is documented, but joining is decided by
whether the next letter has a final form, so the unmapped letter also breaks the form of the letter
before it. Here that shows twice: the 06C0 stays raw, and the heh in front of it takes its initial
form `FEEA` instead of its medial form `FEEC`.

## Fix

One row in the shared table, `[0x06C0, 0xFBA4, 0xFBA5], // Heh with yeh above`, plus the matching line
in `charset.arabic.txt` and a test covering both shapers and the round trip, which is the shape the
maintainer used for entry 22 in pull request 16. Proposed in [issue 17](https://github.com/soimy/arabic-persian-reshaper/issues/17)
and merged as [pull request 18](https://github.com/soimy/arabic-persian-reshaper/pull/18) on 22 Dec 2026: 3 files,
+11, merge commit `4b26337`. Issue 17 closed as completed at the same minute.

Merged is not shipped: the last npm version is 1.1.1 (20 Dec) and the last GitHub release is v1.1.1,
so 1.1.1 still returns `06C0` for `convertArabic('\u06C0')`.

## Scope

The same probe finds two more letters the table does not map: `06C1` HEH GOAL (`FBA6`-`FBA9`, joining
type D) and `06D2` YEH BARREE (`FBAE`, `FBAF`, type R). Both are Urdu rather than Persian, so the
issue names them and leaves their inclusion to the maintainer. The README claims Arabic and Persian,
and `06C0` is the Persian heh with yeh above.

## Notes

Found by rerunning the pair probe from entry 22 against the published 1.1.1 rather than by reading the
table: 7,396 letter-pair cases, clean on every letter the table maps, so the unmapped letters are the
only disagreements left. This is the one of the three that is Persian.

---

## بالعربي

**العَرَض** الهاء مع الياء فوقها (U+06C0) بترجع زي ما هي بدل شكلها التقديمي، والحرف اللي قبلها بيتشكّل غلط. يعني `بۀ` بتترسم باء منفصلة وبعدها كودبوينت خام، وكلمة `خانۀ` بتنتهي بـ`06C0` خام بدل ما الهاء اللي قبلها تاخد شكلها المتوسط والحرف الأخير ياخد شكله النهائي.

**أصغر حالة** `convertArabic('\u06C0')` بترجّع `06C0` والمفروض `FBA4`، و`convertArabic('\u0628\u06C0')` بترجّع `FE8F 06C0` والمفروض `FE91 FBA5`، و`خانۀ` بترجّع `FEA7 FE8E FEE7 FEEA 06C0` والمفروض `FEA7 FE8E FEE7 FEEC FBA5`. المصدر: `UnicodeData.txt` بيدي `FBA4` معزول و`FBA5` نهائي لـ`06C0`، و`DerivedJoiningType.txt` بيحط `06C0` نوعه R، ومكتبة `arabic-reshaper` في بايثون بترجّع `FBA4` و`FE91 FBA5`.

**السبب** الحرف مش موجود في جدول `letters` في `shaper.js`، نفس عيب المدخل ٢٢ بحرف واحد فرق. الحرف غير المعروف بيعدي زي ما هو، لكن قرار الوصل بيعتمد على إن الحرف اللي بعده له شكل نهائي، فالحرف المجهول بيكسر شكل اللي قبله كمان.

**الإصلاح** سطر واحد `[0x06C0, 0xFBA4, 0xFBA5]` في الجدول المشترك، مع سطر في `charset.arabic.txt` وتست بيغطي الشيبيرين والـround trip، بنفس شكل PR ١٦. مقترح في issue ١٧ واتدمج في PR ١٨ يوم ٢٢ ديسمبر ٢٠٢٦ (٣ ملفات، +١١، merge commit `4b26337`)، والإيشو ١٧ اتقفل completed في نفس الدقيقة. بس **المدمج مش المنشور**: آخر نسخة على npm هي ١.١.١ من ٢٠ ديسمبر، وآخر release على GitHub برضه v1.1.1، يعني ١.١.١ لسه بترجّع `06C0`.

**المدى** نفس الاختبار لقى حرفين كمان مش موجودين في الجدول: `06C1` و`06D2`، وهما أوردو مش فارسي، فالإيشو بيسميهم وبيسيب قرار ضمهم للمشرف.

**الحالة** اتصلّح واتدمج ٢٢ ديسمبر ٢٠٢٦ عبر PR ١٨ (merge commit `4b26337`)، ولسه مش نازل في نسخة.
