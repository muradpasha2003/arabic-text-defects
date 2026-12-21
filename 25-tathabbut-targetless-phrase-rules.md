# 25 — Tathabbut: three rules of our own hid ordinary sports commentary

**Project** FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts`
**State** fixed, merged 21 Dec 2026 via PR 32, merge commit 19961ca1

- [Pull request 26](https://github.com/FekyBaz/Tathabbut/pull/26) — added the rules
- [Pull request 32](https://github.com/FekyBaz/Tathabbut/pull/32) — removed them, merged 21 Dec 2026

## Symptom

Two ordinary sentences were hidden at 0.93, the severe-profanity score:

```
فشخنة الاهلي امبارح كانت قاسية        HIDE
نقيب المعرضين قال كلمة في الافتتاح   HIDE
```

The first is a sentence about a football club losing. Nothing in it names a person.

## Root cause

Three phrase rules — «فشخ الجبهه», «فشخنة الاهلي», «نقيب المعرضين» — were added from a field list
as bare tokens in `SEVERE_PROFANITY_TOKENS`. The module's own header says severe standalone
profanity is matched directly while milder insults require a personal target; these are insults
with no target requirement, so they fire on any sentence that contains the phrase.

## Why the test suite did not catch it

The claim when the rules merged was "zero collisions in the benign corpus". It was true: the
243-sentence corpus had no football in it. A corpus only speaks for the registers it contains,
and the absence of a sentence type from the set is not evidence that a rule is safe there.

## Fix

The three rules are removed rather than given a target condition: with no target and no measured
field value, each one buys a false positive and nothing else. The benign corpus gains a sports
register, 243 to 253 sentences, so the next rule that touches that vocabulary meets football.

- the two sentences above and six more sports sentences stay allowed
- extension suite: 843 passed; benign corpus 253 sentences, 0 not-ALLOW
- Android rule port regenerated; the eval corpus decisions are unchanged

## Notes: the review-method failure

This is the third time in this project that a defect was found, fixed, and then found again in the
same shape elsewhere in the same file: the punctuation boundary in the API, then the same boundary
in the extension, then a vocative read as a person's name. Three unlucky bugs would be a
coincidence; this is how rules were reviewed, one rule at a time, never asking where else the same
shape lives.

The check that would stop it is not built yet, on purpose: any rule that uses «يا» has to say how it
tells a person's name from a collective address («يا جماعه», «يا شباب», «يا رجاله», «يا جدعان»).
Whoever writes the next rule should answer that before writing it.

---

## بالعربي

**العَرَض** جملتين عاديتين اتقفلوا بدرجة 0.93 (درجة الشتايم الصريحة): «فشخنة الاهلي امبارح كانت قاسية» و«نقيب المعرضين قال كلمة في الافتتاح». الأولى كلام عن خسارة فريق، ومفيش فيها حد متشتم.

**السبب** تلات قواعد عبارات دخلت من لستة ميدان كتوكنات عريانة في `SEVERE_PROFANITY_TOKENS`. وملف القواعد نفسه بيقول إن الشتايم الخفيفة لازم يكون لها target، والقواعد دي مالهاش target خالص، فأي جملة فيها العبارة بتتقفل.

**ليه التستات ما مسكتش**: ساعتها قلنا «صفر تصادم مع الكوربس»، وده كان صح — الكوربس ما كانش فيه كورة. الكوربس بيتكلم بس عن الـregisters اللي جواه، وغياب نوع جملة منه مش دليل إن القاعدة آمنة فيه.

**الإصلاح** التلات قواعد اتشالت بدل ما يتضاف لها شرط target، لأن قاعدة بلا target وبلا قيمة ميدانية متقاسة بتشتري false positive وبس. والكوربس زاد register رياضي (243 → 253).

**ملاحظة على طريقة المراجعة** دي تالت مرة في المشروع ده نلاقي عيب، نصلحه، ونلاقي نفس الشكل في مكان تاني في نفس الملف. دي مش تلات صدف، ده نتيجة إن كل قاعدة بتتراجع لوحدها من غير ما حد يسأل «فين نفس الشكل ده تاني؟». والفحص اللي هيمنع ده — أي قاعدة فيها «يا» لازم تقول إزاي بتفرّق بين اسم شخص ونداء جماعي — لسه مش مبني بقصد.

**الحالة** اتصلّح واتدمج ٢١ ديسمبر عبر PR ٣٢ (merge commit 19961ca1).
