# 27 — Tathabbut: the word after «يا» was still a target, because the list only held nine

**Project** FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts`
**State** fixed, merged 23 Dec 2026 via PR 38

- [Pull request 38](https://github.com/FekyBaz/Tathabbut/pull/38) — merged 23 Dec 2026
- Merge commit [`66bb156`](https://github.com/FekyBaz/Tathabbut/commit/66bb1565693c94a7bd457683293c64acdac4ecf0)

## Symptom

Entry 26 fixed the reported sentence by excluding nine group words from the vocative rule. The
same sentence shape keeps failing on the words the list does not name:

```
انا عبيط يا عالم ولا ايه      HIDE
انا عبيط يا جمهور             HIDE
انا اهبل يا فريق              HIDE
انا عبيط يا حبايب             HIDE
```

All four are ordinary talk, hidden at the same score and under the same label as before.

## Smallest failing case

The rule as it stands on main after PR 37:

```js
const WORD_START = "(?<!\\p{L})", WORD_END = "(?!\\p{L})";
const rule = new RegExp(
  `${WORD_START}(?:غبي|اهبل|فاشل|حمار|عبيط|تيس|خروف|خرونج|ندل|حقير|وسخ|موكوس)\\s+يا\\s*` +
  `(?!جماع|شباب|رجال|جدعان|ناس|ولاد|عيال|اصحاب|خوان|اهل)\\p{Script=Arabic}+${WORD_END}`, "u");

rule.test("عبيط يا عالم");    // true - the tenth word
rule.test("عبيط يا جمهور");   // true
rule.test("عبيط يا حسن");     // true - a name, and the rule cannot tell the two apart
```

The last line is the whole defect: one regex answer for two different things.

## Root cause

The rule treats the word after «يا» as the person being insulted. A blocklist of group words
cannot close that: the class of crowd address is open («يا عالم», «يا جمهور», «يا فريق», «يا
حبايب», and the next one), while the list only grows one complaint at a time. Each word missing
from the list is a false positive on ordinary talk.

## Fix

The rule no longer infers anything from the word after «يا». A target has to be marked by the
sentence itself: a second-person pronoun within the next two words.

```
غبي يا حسن انت بتعمل ايه     HIDE   (marked)
عبيط يا حسن، انت مين         HIDE   (marked)
انت عبيط يا حسن              HIDE   (second-person rule, unchanged)
عبيط يا جماعه                ALLOW
انا عبيط يا عالم ولا ايه     ALLOW
```

The marker is the pronoun and not the ـك suffix: «غبي ياحسن ده هيوديك للهاوية» carries a
second-person object in «هيوديك», but a noun's possessive takes the same suffix and is everywhere
(«بيتك», «شغلك», «حبيبك»), so the suffix would buy the same false-positive class back.

- extension suite 918 → 932 passed
- benign corpus 260 → 264 sentences, 0 not-ALLOW (the four sentences above joined it)
- the rule fired on 0 of the 553 abuse-labelled rows in `eval/` before the change, so no measured
  true positive is lost by gating it
- Android rule port regenerated, 987 texts in `corpus-expected.psv`

The cost, stated in the pull request and held by a test: «غبي يا حسن» on its own is now allowed.
It is a real insult with a real target, and the sentence gives a regex nothing to verify that
target with.

## Notes: the fourth time, and why the check still is not built

1. the API allowed what the extension hid, because it read a different text — entry 20, PR 24
2. an Arabic punctuation boundary hid a one-word comment while the bare word passed — entry 23, PR 31
3. three of our own phrase rules hid ordinary sports commentary — entry 25, PR 32
4. a crowd word after «يا» read as a person's name — entry 26, PR 37
5. and the fix for 4 was a list of nine words, which is the same mistake with more entries — this entry

The check entry 25 asked for — any rule that uses «يا» must say how it tells a name from a
collective address — is still not built. This change gives the first rule that answer in code
rather than in a list; the check itself would make the next one answer it before review.

---

## بالعربي

**العَرَض** المدخل 26 صلّح الجملة المبلَّغ عنها باستثناء تسع كلمات نداء جماعي، ونفس الشكل لسه بيفشل على الكلمة العاشرة: «انا عبيط يا عالم ولا ايه»، «انا عبيط يا جمهور»، «انا اهبل يا فريق»، «انا عبيط يا حبايب» — كلهم بيتقفلوا زي الأول.

**السبب** القاعدة بتقرا الكلمة اللي بعد «يا» كإنها الشخص اللي اتشتم. وده مش بيتقفل بقايمة، لأن نداء الجماعة class مفتوح، وكل كلمة ناقصة من القايمة = false positive على كلام عادي.

**الإصلاح** القاعدة مابقتش تستنتج حاجة من الكلمة اللي بعد «يا»: الـtarget لازم الجملة نفسها تحدده، بضمير مخاطبة في الكلمتين اللي بعدها. «غبي يا حسن انت بتعمل ايه» بيتقفل، و«انا عبيط يا عالم ولا ايه» بيعدي. والعلامة هي الضمير مش لاحقة ـك، لأن «بيتك» و«شغلك» و«حبيبك» كلهم بنفس اللاحقة.

**المقاس** السويت 918 → 932، الكوربس 260 → 264 بصفر not-ALLOW، والقاعدة القديمة ما كانتش بتضرب على ولا صف من 553 صف مبلَّغ عنه كإساءة، فمفيش true positive متقاس اتضاع.

**التكلفة** «غبي يا حسن» لوحده بقى ALLOW، وده متسجل في تست بيقول السبب.

**الحالة** اتصلح وPR 38 اتدمج 23 Dec 2026؛ كوميت الدمج `66bb156`.
