# 23 — Tathabbut: three rules ended a phrase on a list of punctuation

**Project** FekyBaz/Tathabbut, `extension/src/policy.ts` and `extension/src/egyptian-arabic-abuse.ts`
**State** fixed, merged 21 Dec 2026 via PR 31, merge commit 95bb3490

- [Pull request 31](https://github.com/FekyBaz/Tathabbut/pull/31) — merged 21 Dec 2026, from the `muradpasha2003` fork, head commit `0f3e58d`

## Symptom

A comment that is one word and an Arabic semicolon passed while the same word with a full stop
was hidden.

```
غبي      HIDE        غبي؛    ALLOW
خروف     HIDE        خروف؛   ALLOW
ده غبي   HIDE        ؛ده غبي ALLOW
```

## Root cause

Three rules wrote their word boundary as a hand-picked list of punctuation characters,
`^[\s،,.!?؟]*` and `[\s،,.!?؟]*$`, instead of ending on a letter. U+061B ARABIC SEMICOLON,
U+06D4, U+066B and U+066C, and every other character outside the list, ended the phrase for a
reader but not for the rule.

## The sweep

Eight rules carried that character class. Five could not open a hole, checked by running them:
`ar-vocative-3alaq` and `ar-second-person-3alaq` are covered by `ar-eg-vocative-insult` and
`ar-eg-second-person-insult`, which use letter lookarounds («يا علق؛» and «انت علق؛» hide), and
the three Arabizi rules already end on `\b`, which accepts «؛» («enta 7mar؛», «kosomak؛» hide).

Three were real misses: `ar-standalone-insult`, `ar-eg-standalone-kharoof` and
`ar-eg-nominal-putdown`. The first is the one that matters: a one-word comment is an ordinary
shape on a feed.

## Fix

`^[\s،,.!?؟]*` and `[\s،,.!?؟]*$` become `^\P{L}*` and `\P{L}*` in the three rules, so any
non-letter ends the phrase. A meta test walks every compiled rule and fails when a pattern uses
the punctuation list as a boundary, naming the file, the rule id, the pattern and the fix, unless
another rule covers the same phrase.

- new test file: 12 cases, 8 of them fail on the code before the fix
- extension suite: 829 passed before, 841 after
- Android rule port regenerated; `corpus-expected.psv` byte-identical, so no eval text changes
  decision

---

## بالعربي

**العَرَض** كومنت كلمة واحدة وراها فاصلة عربية بيعدّي، ونفس الكلمة بنقطة بتتخفي: «غبي» HIDE و«غبي؛» ALLOW، ونفس الحكاية في «خروف؛» و«اوساخ؛» و«؛ده غبي».

**السبب** تلات قواعد كتبت حد الكلمة كقايمة ترقيم بإيدها (`^[\s،,.!?؟]*`) بدل ما تخلص على حرف. الفاصلة العربية «؛» والنقطة الأردية «۔» وفواصل الأرقام «٫» «٬» — وأي حرف تاني بره القايمة — بيقفلوا الجملة عند القارئ مش عند القاعدة.

**الـsweep** تمن قواعد فيهم الـclass. خمسة مش بيفتحوا ثقب (متأكد بالتشغيل: قاعدتين معلقين ورا قاعدتين بيستخدموا lookaround، وتلاتة فيهم `\b` بيقبل «؛» أصلاً)، وتلاتة كانوا ثقب حقيقي واتصلحوا.

**الإصلاح** `^\P{L}*` و`\P{L}*` بدل القايمة في التلات قواعد، زائد تست ميتا بيمشي على كل القواعد ويفشل لو أي واحدة استخدمت قايمة الترقيم كحد، وبيقول الملف والـrule id والباترن والإصلاح.

**الحالة** اتصلّح واتدمج ٢١ ديسمبر عبر PR ٣١ (merge commit 95bb3490).
