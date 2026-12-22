# 26 — Tathabbut: a crowd word after «يا» was read as the name of the person insulted

**Project** FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts`
**State** fixed, merged 22 Dec 2026 via PR 37, merge commit 7bea1391

- [Pull request 37](https://github.com/FekyBaz/Tathabbut/pull/37) — merged 22 Dec 2026

## Symptom

A comment under a match post was hidden at 0.93, the severe-profanity score, and labelled
`harassment.ar-eg-insult-ya-name`:

```
هو انا عبيط يا جماعه ولا اهبل ؟؟.بحب دايما اتفرج ع الماتش دا لغاية دلوقت   HIDE
```

The writer is asking about himself and addressing the group. Nobody is being insulted.

## Smallest failing case

The rule is rule 10 in `EGYPTIAN_ARABIC_PROFANITY_PATTERNS`, "insult + vocative name". Run it on
its own, before the fix:

```js
const WORD_START = "(?<!\\p{L})", WORD_END = "(?!\\p{L})";
const rule = new RegExp(
  `${WORD_START}(?:غبي|اهبل|فاشل|حمار|عبيط|تيس|خروف|خرونج|ندل|حقير|وسخ|موكوس)\\s+يا\\s*\\p{Script=Arabic}+${WORD_END}`,
  "u");

rule.test("عبيط يا حسن");     // true  - a named target, correct
rule.test("عبيط يا جماعه");   // true  - wrong: «يا جماعه» is the crowd, not a name
```

## Root cause

The rule accepts any Arabic word after «يا» as the name of the person the insult is aimed at. In
«عبيط يا جماعه» the word after «يا» is a collective-address noun, so the rule fires with no named
target at all — the exact condition the module's own header says a milder insult must meet.

## Why the test suite did not catch it

Rule 10 was tested with names only («غبي يا حسن», «غبي يا حسام»). The benign corpus had no
sentence where an insult sits next to «يا» and a crowd word, so a rule that cannot tell the two
apart passed every test that existed.

## Fix

A negative lookahead for group-address words between «يا» and the word the rule reads as a name:

```
(?!جماع|شباب|رجال|جدعان|ناس|ولاد|عيال|اصحاب|خوان|اهل)
```

- the reported sentence and six more group-address sentences stay allowed; `يا جماعة` with the
  ta marbuta is covered because the lookahead matches the stem
- an insult aimed at a named person still hides: «غبي يا حسن», «عبيط يا محمد», «انت عبيط يا حسن»,
  «غبي يا حسام»
- `extension/src/vocative-group-address.test.ts` holds both sides: the reported sentence, seven
  group-address forms, four named targets
- benign corpus gains a group-vocative register, 253 to 260 sentences, 0 not-ALLOW
- Android rule port regenerated (`RulesData.java`, `corpus-expected.psv`); extension suite 918
  passed on the merged commit 7bea1391

## Notes: the list is not the check entry 25 asked for

Entry 25 closed with a rule for whoever writes the next «يا» rule: say how you tell a person's name
from a collective address. Rule 10 now answers with a list of nine words. A list is not a
structural test, and the same sentence shape still fails on the words it does not name:

```js
rule.test("انا عبيط يا عالم ولا ايه");   // true - «يا عالم» is the same crowd address
rule.test("انا عبيط يا جمهور");          // true
rule.test("انا اهبل يا فريق");           // true
rule.test("انا عبيط يا حبايب");          // true
```

So the fourth time this file produces the same shape is already visible in the fix itself. The
answer that would close it is not a longer list: either the rule stops reading a word after «يا»
as a target unless something marks it as a name, or it stops firing without a second-person
marker. That is the next entry, not this one.

---

## بالعربي

**العَرَض** كومنت تحت بوست ماتش اتقفل بدرجة 0.93 واتسمّى `harassment.ar-eg-insult-ya-name`: «هو انا عبيط يا جماعه ولا اهبل ؟؟.بحب دايما اتفرج ع الماتش دا لغاية دلوقت». صاحبه بيسأل عن نفسه وبيكلّم الجروب، ومفيش حد متشتم.

**أصغر حالة** القاعدة رقم 10 («شتيمة + يا + اسم») بتقبل أي كلمة عربية بعد «يا» كإنها اسم الشخص اللي اتشتم. في «عبيط يا جماعه» الكلمة اللي بعد «يا» نداء جماعي، فالقاعدة بتضرب من غير أي target — وده بالظبط الشرط اللي رأس الملف نفسه بيقول إن الشتيمة الخفيفة لازم تحققه.

**ليه التستات ما مسكتش**: القاعدة اتجرّبت بأسماء بس («غبي يا حسن»)، والكوربس ما كانش فيه جملة فيها شتيمة جنب «يا» ونداء جماعي.

**الإصلاح** negative lookahead لتسع كلمات نداء جماعي بين «يا» والكلمة اللي القاعدة بتقراها اسم. الجملة المبلَّغ عنها وست جمل تانية بقت ALLOW، والأسماء لسه بتتقفل («غبي يا حسن» وأمثلتها)، والكوربس زاد register نداء جماعي (253 → 260) بصفر not-ALLOW، وبورت أندرويد اتولّد من جديد، والسويت 918 نجحت على 7bea1391.

**ملاحظة**: القايمة مش هي الفحص اللي المدخل 25 طلبه. نفس الشكل لسه موجود في «يا عالم»، «يا جمهور»، «يا فريق»، «يا حبايب» — وده مدخل جديد، مش ده.

**الحالة** اتصلّح واتدمج ٢٢ ديسمبر عبر PR 37 (merge commit 7bea1391).
