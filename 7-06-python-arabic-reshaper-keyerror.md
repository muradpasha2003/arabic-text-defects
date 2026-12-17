# 06 — python-arabic-reshaper: KeyError when every ligature is disabled individually

**Project** mpcabd/python-arabic-reshaper  
**State** withdrawn 16 Dec 2026

- [Pull request 109](https://github.com/mpcabd/python-arabic-reshaper/pull/109) — closed 16 Dec 2026, not merged: we withdrew it ourselves

## Symptom

reshape() raises KeyError: -1 on any non-empty text when every ligature is disabled one by one while support_ligatures stays on.

## Smallest failing case

```python
from arabic_reshaper import ArabicReshaper
from arabic_reshaper.ligatures import LIGATURES

config = {name: False for name, _ in LIGATURES}
config['support_ligatures'] = True
ArabicReshaper(config).reshape('سلام')   # KeyError: -1
```

## Root cause

The enabled patterns are joined with |, and with none enabled the joined pattern is empty, which compiles to '' and matches at every position. match.groups() is then empty, the group index falls back to -1, and the form lookup raises.

## Fix

Guard the empty pattern so no ligature match is attempted when none is enabled.

## Notes

Reachable from the library's own API: config_for_true_type_font() enables a ligature only when the font has all of its glyphs, so a font with the letter forms and no ligature glyphs produces exactly this configuration.

---

## بالعربي

**العَرَض** لو كل الليجامنتس اتقفلت واحدة واحدة وsupport_ligatures لسه شغال، أي نص مش فاضي بيرمي KeyError: -1.

**السبب** الباترنز بتتجمع بـ|، ولما مفيش ولا واحد شغال الباترن بيبقى فاضي وبيطابق في كل مكان، فالمجموعة بتطلع فاضية والفهرس بيرجع لـ-1.

**الإصلاح** حماية الباترن الفاضي عشان مفيش محاولة مطابقة أصلاً.

**الحالة** اترجع ١٦ ديسمبر (PR ١٠٩)، من غير دمج.
