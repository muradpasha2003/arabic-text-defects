# 10 — Next.js: a route segment outside Latin-1 takes the whole build down

**Project** vercel/next.js  
**State** open pull request

- [Issue 97890](https://github.com/vercel/next.js/issues/97890) — open, reported 25 Aug 2026
- [Pull request 103336](https://github.com/vercel/next.js/pull/103336) — open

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

---

## بالعربي

**العَرَض** أي مجلد روت فيه حرف فوق U+00FF بيخلي next build يرمي InvalidCharacterError وقت الـprerender.

**السبب** btoa بياخد كود يونيت واحد لبايت واحد وبيرمي على أي حاجة فوق U+00FF، فالـfallback اللي موجود أصلاً للسيناريو ده بيفشل بالظبط في مكانه.

**الإصلاح** هيلبر واحد: تحويل لـUTF-8 بـTextEncoder وبعدين base64url، والقيم اللي btoa بيقبلها تعدي زي ما هي عشان المفاتيح القديمة متتحركش.

**الحالة** مفتوح (PR ١٠٣٣٣٦)، والـissue الأصلية مفتوحة من أغسطس ٢٠٢٦.
