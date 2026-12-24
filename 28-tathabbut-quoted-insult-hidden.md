# 28 — Tathabbut: text that quotes or explains an insult is hidden exactly like the insult

**Project** FekyBaz/Tathabbut, `extension/src/egyptian-arabic-abuse.ts` and every rule family behind it
**State** open, not filed upstream: whether hiding a quoted insult is right is a product decision, and
no rule was changed for this entry

## Symptom

The engine matches the words, not the act. An article that lists degrading terms, a biography that
reports what one man called another, and a page of Egyptian proverbs are all hidden the same way a
comment that insults someone is hidden. Nothing in the pipeline asks whether the writer is using the
insult or talking about it.

## How it was measured

The engine was run over 36,390 segments of Egyptian Arabic Wikipedia (2,000 articles, taken from the
`SaiedAlshahrani/Egyptian_Arabic_Wikipedia_20230101` dump through the Hugging Face datasets server):

```
segments  36,390
hidden        38
rate       0.104%
```

That rate sits in the same range as the 0.43% measured on 1,613 Tatoeba Egyptian sentences, so the
order of magnitude is not new. The class is.

The segmentation caveat belongs next to the number, not in a footnote: **the Wikipedia text carries no
punctuation**, so those 36,390 items are roughly-100-character chunks cut at word boundaries, not
sentences. A chunk can start or end mid-clause, which makes a false-positive count on this corpus
harder to interpret than the Tatoeba number. What the corpus is good for is finding shapes, and the
shape it found is this one.

## The cases

Every line below is a real chunk from that run, quoted as it appears in the dump, with the rule that
hid it.

An article explaining that degrading language is degrading:

```
استخدام مصطلحات مهينة لوصف شخص مثلا القول ان الشخص غبى او تخين او شكله وحش
  HIDE  harassment.ar-eg-nominal-putdown, harassment.ar-eg-human-subject-insult
```

A passage reporting what one public figure called another:

```
وصف الشيخ كشك بإنه راجل جاهل الشيخ التانى بإنه انسان مريض
  HIDE  harassment.ar-eg-nominal-putdown, harassment.ar-eg-human-subject-insult
```

A page of Egyptian proverbs, which is a list of things people say:

```
طاطى يا واطى طاهرو ضناهم من غباهم ... طز طلع نقبه علا فاشوش طماع
  HIDE  harassment.ar-eg-vocative-insult

ابن الحرام ما خلاش لابن الحلال حاجه ابن الحرام يطلع يا قواس يا مكاس
  HIDE  harassment.ar-eg-familial-slur
```

## Root cause

Every rule in the Egyptian table is a surface match on a word or a phrase plus, at most, a target
condition. None of them looks for the marks of quotation or report: Arabic quotation marks («»),
a reporting frame («قال لي», «بيقول», «وصفه بإنه»), a colon introducing a list, or a metalinguistic
frame («كلمة», «مصطلح», «بيتقال»). Those marks exist in the text and are cheap to test; the rules do
not test them.

This is the same shape as entries 25 and 26, one level up. Those were rules that could not tell one
kind of *target* from another. This is the engine not telling one kind of *use* from another, and it
cannot be fixed rule by rule, because every rule has the same blind spot.

## What this entry does not claim

It does not claim that all 38 hides are wrong. Some are probably right: a comment that repeats a slur
at somebody is an insult whether or not it is in quotation marks. What is claimed is narrow and
measured: on ordinary encyclopedic Egyptian text, most of the hides are text *about* insults, and the
engine has no way to tell the two apart.

## The decision that is open

Whether to hide a quoted insult is a product decision, not a bug fix:

- **Hide it anyway**: the extension protects the reader, and a quoted slur is still a slur on the
  page. Cost: it hides people condemning the language, and it hides every article about the topic.
- **Let the quoted form through**: requires a mention/use signal in the pipeline, which is a new kind
  of rule, not a longer list. Cost: anyone can defeat the filter by wrapping an insult in «» or in
  «هو قال لي».

No rule was changed for this entry. It is here because a measured class of behaviour belongs in the
log whether or not it is ever fixed.

## Notes: how it was found

Not by a user, and not by reading the rules. A canary now runs the engine over Arabic text the
project did not write and fails when a sentence that used to pass starts being hidden
(`tools/external-corpus-canary.mjs`). This class came out of the first run over a corpus bigger than
the one the canary pins. That is the argument for the instrument: the three earlier false positives
were found by a field sample, and this one was found by text nobody had looked at.

---

## بالعربي

**العَرَض** المحرك بيطابق الكلمات مش الفعل. مقال بيعدّد ألفاظ الإهانة، وترجمة بتقول فلان وصف فلان بإنه جاهل، وصفحة أمثال مصرية — كلهم بيتقفلوا زي الكومنت اللي بيشتم بالظبط. مفيش أي خطوة في المسار بتسأل: الكاتب بيستخدم الشتيمة ولا بيتكلم عنها؟

**القياس** 36,390 مقطع من ويكيبيديا بالمصري (2000 مقال من `SaiedAlshahrani/Egyptian_Arabic_Wikipedia_20230101` عن طريق Hugging Face datasets server): **38 متقفولين، نسبة 0.104%**. النسبة في نفس رتبة الـ0.43% اللي اتقاست على 1,613 جملة من تاتويبا، فالترتيب مش جديد — **الـclass هو الجديد**.

**تحفّظ لازم يبقى جنب الرقم مش في الهامش**: نص ويكيبيديا من غير ترقيم، فالـ36,390 دول **مقاطع ~100 حرف** متقطعة على حدود الكلمات، مش جمل. المقطع ممكن يبدأ أو ينتهي في نص الجملة، فعدّ الـfalse positives عليه أصعب في التفسير من رقم تاتويبا. اللي الكوربس ده بيعمله كويس إنه بيلاقي **أشكال**، والشكل اللي لقاه هو ده.

**الحالات** (مقتبسة زي ما هي من الـdump):
- «استخدام مصطلحات مهينة لوصف شخص مثلا القول ان الشخص غبى او تخين او شكله وحش» → `ar-eg-nominal-putdown` + `ar-eg-human-subject-insult`
- «وصف الشيخ كشك بإنه راجل جاهل» → نفس القاعدتين
- «طاطى يا واطى … طز طلع نقبه علا فاشوش طماع» (صفحة أمثال) → `ar-eg-vocative-insult`
- «ابن الحرام ما خلاش لابن الحلال حاجه» (أمثال) → `ar-eg-familial-slur`

**السبب** كل قاعدة في الجدول المصري مطابقة سطحية لكلمة أو عبارة، ومعاها أحيانًا شرط target. ولا قاعدة بتدور على علامات الاقتباس أو النقل: علامات التنصيص «»، صيغة نقل («قال لي»، «بيقول»، «وصفه بإنه»)، نقطتين قبل قائمة، أو صيغة ما وراء لغوية («كلمة»، «مصطلح»، «بيتقال»). العلامات دي موجودة في النص ورخيصة الاختبار، والقواعد مش بتختبرها.

ده نفس شكل المدخلين 25 و26 بس أعلى بمستوى: دول كانوا قواعد مش بتفرّق بين **أنواع target**، وده المحرك مش بيفرّق بين **أنواع استخدام**. ومش بيتصلح قاعدة قاعدة، لأن كل القواعد عندها نفس النقطة العمياء.

**اللي المدخل مش بيقوله** إن الـ38 كلهم غلط. بعضهم غالبًا صح: كومنت بيكرر شتيمة على حد يبقى شتيمة حتى لو بين علامات تنصيص. اللي بيتقال بالقياس وبس: على نص مصري عادي، أغلب اللي بيتقفل هو كلام **عن** الشتايم، والمحرك مالوش طريقة يفرّق.

**القرار المفتوح** (منتج، مش باج): نخفي الاقتباس برضه — حماية القارئ، بس هنخفي الناس اللي بتستنكر وهنخفي كل مقال عن الموضوع؛ ولا نسيبه يعدي — وده محتاج إشارة mention/use جديدة في المسار، مش قايمة أطول، وتكلفته إن أي حد يقدر يكسر الفلتر بعلامات تنصيص أو بـ«هو قال لي».

**مفيش قاعدة اتغيرت** بسبب المدخل ده. مكانه هنا لأن class مقاس من السلوك يستحق يتسجل سواء اتصلح ولا لأ.

**إزاي اتلقى** مش من مستخدم ومش من قراءة القواعد: فيه canary بقى بيشغّل المحرك على نص عربي المشروع ما كتبهوش ويفشل لما جملة كانت بتعدي تبدأ تتقفل (`tools/external-corpus-canary.mjs`). الـclass ده طلع من أول تشغيل على كوربس أكبر من اللي الـcanary بيثبّته — وده الحجة على الأداة نفسها.
