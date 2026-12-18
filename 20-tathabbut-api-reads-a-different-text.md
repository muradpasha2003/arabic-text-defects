# 20 — Tathabbut API: the server reads a different text than the extension

**Project** FekyBaz/Tathabbut, `backend/src/tathabbut_api/classifier.py`
**State** fixed, merged 18 Dec 2026 via PR 24, merge commit ae72c2b

- [Pull request 24](https://github.com/FekyBaz/Tathabbut/pull/24) — merged 18 Dec 2026, from the `muradpasha2003` fork, commit `037f28c`

## Symptom

The same phrase that the extension hides is allowed by the API that the extension
sends text to when a user configures a remote provider. Two smallest cases:

```python
classify("هقتلك؛")    # -> []        extension: threats
classify("انت غبي؛")  # -> []        extension: harassment
```

Thirteen of sixteen probe phrases came back different: the extension hid every one of
them and the API returned no label.

## Smallest failing case

```python
from tathabbut_api.classifier import classify
from tathabbut_api.schemas import ClassifyRequest

classify(ClassifyRequest(text="هقتلك؛", enabled_categories=["threats"])).labels  # []
```

`؛` here is U+061B ARABIC SEMICOLON. The extension returns `threats` for the same string.

## Root cause

Two independent gaps, both measured by running the two engines rather than reading them.

The word boundary was a hand-written character class, `(?:^|[\s،,.!?؟])` before the
phrase and `(?=$|[\s،,.!?؟])` after it. The extension's rules end on `(?<!\p{L})` and
`(?!\p{L})` (`extension/src/policy.ts`), so any character that is not a letter ends the
phrase there. U+061B, U+06D4 (Urdu full stop), U+066B and U+066C (Arabic numeric
separators), and every other character outside the class broke the match on the API
side only.

`_normalize_for_rules` was also behind `normalizeForRules`: it had no NFKC, no
emoji-as-separator, no removal of a symbol inside an Arabic word (`غب.ي`, `غ*بي`), no
re-joining of single spaced letters (`غ ب ي`), and no multi-dot separator. Each one is
a way of writing the same phrase that the local engine hides and the API let through.

## Fix

[pull request 24](https://github.com/FekyBaz/Tathabbut/pull/24), merged 18 Dec 2026 as `ae72c2b`: the Arabic patterns use
`(?<![^\W\d_])` and `(?![^\W\d_])`, and `_normalize_for_rules` follows
`normalizeForRules` step for step, including the same resegmentation DP and vocabulary.

- before: 13 failed, 41 passed (`pytest`, `backend/`)
- after: 54 passed
- extension: 34 files, 780 tests passed, untouched
- `ruff check src tests`: clean

## Notes

The API keeps its own smaller vocabulary, 16 rules against the extension's 101, so the
two do not agree on every phrase by design. `انتوا فاشلين؛` is still allowed by the API
because it has no `فاشلين` form: vocabulary, not normalization, and out of scope for
this fix. The pull request names that difference instead of hiding it.

---

## بالعربي

**العَرَض** نفس الجملة اللي الإكستنشن بيخفيها بيعدّي من الـAPI اللي الإكستنشن بيبعتله النص لما المستخدم يظبّط مزوّد خارجي. أصغر حالتين: `هقتلك؛` و`انت غبي؛` — الإكستنشن threats وharassment، والـAPI بيرجّع فاضي. من 16 جملة اختبرتها، 13 مختلفة.

**السبب** حاجتين، والاتنين متقاسين بتشغيل المحركين مش بقراية الكود: حدود الكلمة كانت class مكتوب بالإيد `[\s،,.!?؟]`، فالفاصلة العربية `؛` والنقطة الأردية `۔` وفواصل الأرقام `٫` `٬` بتقطع المطابقة في الـAPI بس، والإكستنشن بيستخدم `(?<!\p{L})` و`(?!\p{L})`. وكمان `_normalize_for_rules` كان ناقصه خمس خطوات موجودة في `normalizeForRules`: NFKC، الإيموجي كفاصل، شيل الرمز اللي جوّه الكلمة، لمّ الحروف المفصولة بمسافات، والنقط المتعددة.

**الإصلاح** في PR ٢٤: الحدود بقت lookaround على الحروف، والتطبيع بقى بيمشي خطوة بخطوة زي المحرك المحلي بنفس الـDP ونفس القاموس. قبل: 13 failed و41 passed. بعد: 54 passed. والإكستنشن ما اتلمسش: 780 تست passed.

**الحالة** اتصلّح واتدمج ١٨ ديسمبر عبر PR ٢٤ (merge commit ae72c2b).
