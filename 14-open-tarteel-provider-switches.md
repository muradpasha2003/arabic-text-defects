# 14 — open-tarteel: provider switches in the filters sheet could drift from Settings

**Project** adelpro/open-tarteel  
**State** closed as a duplicate on 15 Dec 2026

- [Pull request 123](https://github.com/adelpro/open-tarteel/pull/123) — closed on 15 Dec 2026 as a duplicate of [#121](https://github.com/adelpro/open-tarteel/pull/121), open, which already adds the Providers group for issue 118

## Symptom

The filters sheet could narrow the list by source but could not turn a provider off, so that choice
lived only in Settings. Two places writing the same preference with their own copy of the rule is
how the two drift apart.

## Smallest failing case

Not a crash: an absence. There is no control in the filters sheet that turns a provider off, and the
"last provider stays on" rule existed only inside the Settings switches. The case that shows it is a
user turning off every provider from the sheet, which was not possible at all.

## Root cause

The `enabled-sources` value is written by the Settings switches alone. Any second control that writes
it has to reimplement the keep-one-on rule, and a reimplementation is what drifts.

## Fix

The filters sheet's Providers group writes the same `enabled-sources` value, and both controls now
call one shared helper for keeping the last provider on. `PROVIDER_SOURCES` is the single ordered
list both render, which is also what keeps the MP3Quran v4 flag hiding that provider in both places.

## Notes

Eight new tests, 635 to 643 passing. They cover a provider with no reciters loaded, turning one on
and off, the last one staying on, and Clear all leaving the providers alone.

## Outcome

Closed by us on 15 Dec 2026. [#121](https://github.com/adelpro/open-tarteel/pull/121) already adds
the Providers group for issue 118 and is open, so a second pull request for the same control would
have split the review. The drift it describes is real and is what #121 removes; nothing about the
finding changed.

---

## بالعربي

**العَرَض** مش كراش، ده غياب: مفيش زرار في شيت الفلاتر بيقفل مزوّد، فالقرار ده كان موجود في الإعدادات بس. مكانين بيكتبوا نفس القيمة وكل واحد بيعيد كتابة القاعدة هو الطريق إنهم يختلفوا.

**السبب** قيمة `enabled-sources` بي كتبها سويتشات الإعدادات لوحدها، وأي كنترول تاني بيكتبها لازم يعيد كتابة قاعدة «آخر مزوّد يفضل شغال».

**الإصلاح** جروب المزوّدين في شيت الفلاتر بقى بيكتب نفس القيمة، والاتنين بينادوا هيلبر واحد للقاعدة. `PROVIDER_SOURCES` هي القائمة المرتّبة الوحيدة اللي الاتنين بيرندروا منها، ودي كمان اللي بتخلي فلاج MP3Quran v4 يخفي المزوّد في المكانين.

**الحالة** اتقفل كـduplicate في ١٥ ديسمبر (PR ١٢٣)، لأن PR ١٢١ مفتوح وبيضيف نفس الـProviders group للـissue ١١٨. ٨ تستات جديدة كانت في الباتش، ٦٣٥ لـ٦٤٣ ناجحة.
