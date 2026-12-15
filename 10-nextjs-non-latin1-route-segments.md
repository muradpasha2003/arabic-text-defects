# 10 — Next.js: a route segment outside Latin-1 takes the whole build down

**Project** vercel/next.js  
**State** closed as a duplicate on 15 Dec 2026; the defect itself is still unfixed upstream

- [Issue 97890](https://github.com/vercel/next.js/issues/97890) — open, reported 25 Aug 2026
- [Pull request 103336](https://github.com/vercel/next.js/pull/103336) — closed on 15 Dec 2026 as a duplicate of [#97884](https://github.com/vercel/next.js/pull/97884), open since 25 Aug, and [#97955](https://github.com/vercel/next.js/pull/97955), also open

## Symptom

A route directory whose name has any character above U+00FF makes next build throw InvalidCharacterError during prerender.

## Smallest failing case

```
app/ا/page.tsx

next build   # 16.5.1
Error [InvalidCharacterError]: Invalid character
    at btoa (node:buffer:1292:11)
Error occurred prerendering page "/ا"
```

Same app builds on 15.5.29. Segments that survive: café (U+00E9 is inside btoa's range). Segments that crash: ا, خدمات, тест, ١٢٣, 😀.

## Root cause

encodeToFilesystemAndURLSafeString calls btoa(value) on the raw segment name. btoa maps one code unit to one byte and throws on anything above U+00FF, so the fallback that exists for non-ASCII segments fails exactly where it is needed.

## Fix

One helper: encode to UTF-8 bytes with TextEncoder and base64url those, passing values btoa already accepts through unchanged so existing keys do not move.

## Notes

Reported upstream in August as a regression from Next 15 and still open when this fix was opened.

## Outcome

Closed by us on 15 Dec 2026, the same day it was opened. Two pull requests were already on issue
#97890: [#97884](https://github.com/vercel/next.js/pull/97884), opened by the reporter himself on
25 Aug with the same change in the same file plus end-to-end tests for a Korean route group and a
dynamic segment, and [#97955](https://github.com/vercel/next.js/pull/97955), which touches the same
files. Both are still open.

The defect stands: a route segment outside Latin-1 still fails `next build` on 16.5.1, and it builds
on 15.5.29. Issue #97890 stays open. What was withdrawn is a third patch for it, not the finding.

---

## بالعربي

**العَرَض** أي مجلد روت فيه حرف فوق U+00FF بيخلي next build يرمي InvalidCharacterError وقت الـprerender.

**السبب** btoa بياخد كود يونيت واحد لبايت واحد وبيرمي على أي حاجة فوق U+00FF، فالـfallback اللي موجود أصلاً للسيناريو ده بيفشل بالظبط في مكانه.

**الإصلاح** هيلبر واحد: تحويل لـUTF-8 بـTextEncoder وبعدين base64url، والقيم اللي btoa بيقبلها تعدي زي ما هي عشان المفاتيح القديمة متتحركش.

**الحالة** اتقفل كـduplicate في ١٥ ديسمبر (PR ١٠٣٣٣٦)، لأن PR ٩٧٨٨٤ (مفتوح من ٢٥ أغسطس، صاحبه اللي بلّغ عن الـissue) وPR ٩٧٩٥٥ بيعملوا نفس الإصلاح ولسه مفتوحين. العيب نفسه لسه موجود على main، والـissue ٩٧٨٩٠ لسه مفتوحة.
