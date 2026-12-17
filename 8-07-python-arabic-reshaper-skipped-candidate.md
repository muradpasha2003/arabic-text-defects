# 07 — python-arabic-reshaper: a ligature that starts inside a skipped candidate is never tried

**Project** mpcabd/python-arabic-reshaper  
**State** withdrawn 16 Dec 2026

- [Pull request 110](https://github.com/mpcabd/python-arabic-reshaper/pull/110) — closed 16 Dec 2026, not merged: we withdrew it ourselves

## Symptom

When a longer ligature candidate has no form for the position it is in, the scan skips its whole span, so a shorter ligature starting one character later is never considered.

## Smallest failing case

```python
from arabic_reshaper import ArabicReshaper
from arabic_reshaper.ligatures import LIGATURES

reshaper = ArabicReshaper({name: True for name, _ in LIGATURES})
reshaper.reshape('بنر')
# before: U+FE91 U+FEE8 U+FEAE   (beh initial, noon medial, reh final)
# after:  U+FE91 U+FC8A           (beh initial, noon+reh final ligature)
```

## Root cause

re.finditer consumes the whole match span even when the code skips that match, so the scan cannot restart inside it.

## Fix

Replace the finditer loop with a position-by-position scan using pattern.match(text, position): a candidate that cannot be used advances by one character, an applied ligature advances past its span.

## Notes

90 of the 8400 two- and three-letter words checked differ this way with every ligature enabled. The default configuration is unaffected.

---

## بالعربي

**العَرَض** لما مرشح ليجامنت أطول مالوش شكل في الموضع اللي هو فيه، الكود بيتخطى مداه كله، فليجامنت أقصر يبدأ بعده بحرف مبيتجربش خالص.

**السبب** re.finditer بيستهلك مدى المطابقة كله حتى لو الكود رمى المطابقة دي، فمش قادر يبدأ جواها تاني.

**الإصلاح** بدل finditer، مسح موضع موضع بـpattern.match(text, position): المرشح اللي مش قابل للاستخدام يتقدم حرف واحد، واللي بيتطبق يتقدم مداه.

**الحالة** اترجع ١٦ ديسمبر (PR ١١٠)، من غير دمج. ٩٠ من ٨٤٠٠ كلمة اتفحصت بتختلف بالطريقة دي.
