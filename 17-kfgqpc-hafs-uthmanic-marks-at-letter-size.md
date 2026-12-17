# 17 — KFGQPC HAFS Uthmanic Script: three Quranic marks are drawn at letter size and push the line

**Project** the font file `UthmanicHafs1Ver18.ttf`, KFGQPC HAFS Uthmanic Script Regular, taken from
quran.com's own front end (`quran/quran.com-frontend-next`, `production`)
**State** reproduced, not filed. A font has no issue tracker of its own, and the file is distributed
by its publisher, so there is nothing to open a pull request against.

## Symptom

Used directly, the font draws three Quranic marks as a large disc with a dashed ring, at the size of
a letter, and advances the line by 0.70 em where a mark should cost nothing.

## Smallest failing case

```html
<style>
@font-face { font-family:'UH'; src:url('UthmanicHafs1Ver18.ttf') format('truetype'); }
span { font: 160px 'UH'; }
</style>
<span>&#x06DF;</span>   <!-- ARABIC SMALL HIGH ROUNDED ZERO -->
```

In Chrome, with the font loaded:

| code point | advance | ink | GDEF class |
| --- | --- | --- | --- |
| `U+06DF` SMALL HIGH ROUNDED ZERO | **113 px** (0.70 em) | 106 × 98 | 1, base |
| `U+06E3` SMALL LOW SEEN | **113 px** | 106 × 98 | 1, base |
| `U+06EB` EMPTY CENTRE HIGH STOP | **113 px** | 106 × 98 | 1, base |
| `U+06E0` SMALL HIGH UPRIGHT RECT ZERO | 0 px | 32 × 31 | 3, mark |
| `U+06E1` SMALL HIGH DOTLESS HEAD OF KHAH | 0 px | 33 × 27 | 3, mark |
| `U+0628` BEH, for scale | 120 px | 114 × 90 | — |

The real marks in the same font cost zero advance and draw small. These three cost a full letter's
advance and draw a full letter's worth of ink.

![the six marks in Chrome](assets/uthmanic-mark-cells.png)

## Root cause

- The cmap maps each of the three to a composite glyph whose only component is `uni0600`, ARABIC
  NUMBER SIGN, a wide ornament (bounds 96, -210 → 1351, 1045, advance 1442).
- GDEF classifies all three as class 1 (base), not class 3 (mark), so no shaper zeroes the advance.
- None of the font's 107 GSUB lookups references `uni06DF`, `uni06E3` or `uni06EB`, so no
  contextual rule substitutes a correct mark either. Every renderer draws what the cmap says.

## How other fonts handle the same three code points

The correct treatment is not a matter of taste: three independent fonts in the same class give
these three code points zero advance and classify them as marks.

| font | version | U+06DF | U+06E3 | U+06EB | GDEF class |
| --- | --- | --- | --- | --- | --- |
| KFGQPC HAFS Uthmanic Script (`UthmanicHafs1Ver18.ttf`) | 0.18 | **1442** | **1442** | **1442** | **1, base** |
| KFGQPC HAFS Uthmanic Script (`UthmanicHafs_v22.ttf`) | 2.2 | **1442** | **1442** | **1442** | **1, base** |
| Amiri Quran | 1.003 | 0 | 0 | 0 | 3, mark |
| Scheherazade New | 4.500 | 0 | 0 | 0 | 3, mark |
| Noto Naskh Arabic | 2.021 | 0 | 0 | 0 | 3, mark |

So this is not a gap in the Unicode data or a hard problem in the script: it is one file behaving
differently from the fonts that solve it. A Quran app can check its own font the same way in a few
lines of fontTools, and that check is what tells you whether you have this problem.

## Fix

There is no fix here to propose, only a report: the three code points need to map to real marks, or
to glyphs that a GSUB rule substitutes in context.

## Notes

`U+06DF` appears **3,988 times** in the 6,236 verses of the Uthmani text (fetched from quran.com's
API), so a reader meeting this file directly meets the fault constantly. `U+06E3` and `U+06EB`
appear once each.

![Quran 2:5 rendered with this font file](assets/uthmanic-verse-direct.png)

**What this entry does not claim.** It is not a claim about quran.com's own page: the same verse on
quran.com renders correctly, which means their mushaf view does not draw this text through this
file's cmap, or places the marks another way. The comparison is below.

![Quran 2:5 on quran.com, enlarged](assets/uthmanic-verse-qurancom.png)

The same fault, drawn identically, is in `uthmanic_hafs_v22.ttf` — the file the original complaint
mentioned. Its internal name is `kfgqpc_hafs_uthmanic_script`, version 2.2. `U+06DF`, `U+06E3` and
`U+06EB` sit at 1442 with GDEF class 1, none of its 138 GSUB lookups reference them, and rendering
`U+06DF` from it produces an image **pixel-identical** to the v18 one (difference bounding box
empty, maximum channel difference 0). The same holds for the correct mark `U+06E0` in both files.

So this is not one odd build of the font. It is the KFGQPC Hafs file that Quran apps ship, in both
versions we could obtain, and the one in the original complaint is broken exactly like the newer
one. It was obtained from a third-party repository
([seyf4040/QuranToPNG](https://github.com/seyf4040/QuranToPNG)), because the path it used to live at
on quran.com's front end now returns 404; the name table identifies it as the publisher's version
2.2.

![U+06DF and U+06E0 from the v22 file: the same disc, pixel-identical to the v18 render above](assets/uthmanic-v22-mark.png)

---

## بالعربي

**العَرَض** الخط لما بيتحمّل مباشرة بيرسم تلات علامات قرآنية كقرص كبير بحدود متقطعة، بحجم حرف كامل، وبيزحزح السطر ٠٫٧٠ em، بدل ما تكون علامة صغيرة بتكلف صفر.

**أصغر حالة** `U+06DF` لوحده في `<span>` بحجم ١٦٠px والخط متحمّل: في Chrome العرض ١١٣px والحبر ١٠٦×٩٨، بينما `U+06E0` و`U+06E1` في نفس الخط عرضهم صفر وحبرهم ٣٢×٣١.

**السبب** الـcmap بيربط التلاتة بـcomposite مكوّنه الوحيد `uni0600` (ARABIC NUMBER SIGN) اللي عرضه ١٤٤٢، والـGDEF مصنّفهم class 1 (base) مش mark، فمفيش محرك بيصفّر العرض؛ ومفيش ولا lookup من ١٠٧ في الـGSUB بيلمسهم، فمفيش قاعدة سياقية بتبدّلهم بشكل صح.

**مقارنة بالفونتات التانية** التلات كودبوينتس دول عندهم صفر advance ومصنّفين mark في تلات خطوط مستقلة: Amiri Quran 1.003، Scheherazade New 4.500، Noto Naskh Arabic 2.021. الملف بتاعنا (إصدار 0.18) هو الشاذ الوحيد. يعني دي مش ثغرة في بيانات يونيكود ولا مشكلة صعبة في الكتابة، دي ملف واحد بيتصرف غير الباقي.

**الحالة** متعمول إعادة إنتاج، ومش مبلَّغ عنه: الخط ملوش issue tracker، والملف بينشره صاحبه.

**اللي المدخل ده ما بيقولوش** مفيش حاجة عن صفحة quran.com نفسها — نفس الآية على موقعهم بتظهر صح، يعني عرض المصحف عندهم مش بيرسم النص من خلال الـcmap بتاع الملف ده. ونفس العيب، بنفس الرسم بالظبط، موجود في `uthmanic_hafs_v22.ttf` اللي الشكوى الأصلية ذكرته: الاسم الداخلي `kfgqpc_hafs_uthmanic_script` إصدار 2.2، والتلات كودبوينتس بـ1442 وGDEF class 1، ومفيش ولا lookup من 138 في الـGSUB بيلمسهم، ورندر `U+06DF` منه بيطلع صورة **مطابقة بيكسل بيكسل** للي طلعت من نسخة v18 (مفيش فرق في الـbounding box، وأقصى فرق قناة = صفر).

يعني دي مش نسخة غريبة من الخط: ده ملف KFGQPC Hafs اللي تطبيقات القرآن بتشحنه، في النسختين اللي قدرنا نجيبهم، والنسخة اللي في الشكوى الأصلية مكسورة بنفس الشكل. الملف اتجاب من ريبو تالت (seyf4040/QuranToPNG) لأن المسار اللي كان فيه على quran.com بقى 404.
