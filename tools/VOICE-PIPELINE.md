# خط إنتاج الصوت (Gemini TTS عبر `tools speak`)

الموقع بيقرأ الأصوات من `voice/<key>.mp3`. مفيش أي تغيير مطلوب في `index.html`:
نفس الأسماء، نفس المسارات، وزرار «أبطأ» بيعيد تشغيل نفس الملف بسرعة ٦٥٪.

## الملفات
- `voice-manifest.json` — كل ملف صوت بالكلام المظبوط اللي جواه:
  `key`, `file`, `lang` (ar/en), `text`, `style` (تعليمات الأداء), `group`, `note`.
  ١٩٧ عنصر (١٩٦ موجود على الموقع + `ph-r` صوت إنجليزي جديد).
- `tools/regen-voice.sh` — بينده `tools speak` مرة لكل عنصر ويكتب `voice-raw/<key>.wav`.
  (بيشتغل في الصندوق اللي فيه `tools`.)
- `tools/normalize-voice.py` — بيقص السكوت، بيوحّد الصوت على −16 LUFS، بيحوّل mono 24 kHz و64 kbps،
  ويكتب `voice/<key>.mp3`. (بيشتغل في صندوق الملفات اللي فيه ffmpeg.)
- `tools/verify-voice.py` — بيتأكد إن كل عنصر له mp3 ومدته معقولة.

## الخطوات لما الصوت يتختار
1. تأكد من فلاجات `tools speak` الفعلية. لو مختلفة عن الافتراضي:
   `SPEAK_CMD='tools speak --text {text} --style {style} --voice {voice} --out {out}'`
2. عيّنة ٣ عناصر:
   `tools/regen-voice.sh --voice <NAME> --only l2,h-0-0,ok`
   `python3 tools/normalize-voice.py --only l2,h-0-0,ok`
   اسمعهم من الموقع نفسه (كارت الحروف + الحركات) قبل أي توليد كامل.
3. التوليد الكامل:
   `tools/regen-voice.sh --voice <NAME>`
   `python3 tools/normalize-voice.py`
   `python3 tools/verify-voice.py`
4. الرفع على جيت هب (ريبو nour-alislam-site) ثم تحديث `sw.js` (زود رقم النسخة) عشان الكاش يتجدد.

## ملاحظات على النصوص
- أصوات الحروف في `harakat`, `word_letters`, `phonics_sounds` نصّها صوت الحرف مع الحركة (بَ، سْ…)
  والأسلوب بيقول «صوت الحرف فقط من غير اسمه».
- الإنجليزي: `ph-*` أصوات فونيكس، `pw-*` الكلمة كاملة، `pb-*` دمج (صوت … صوت … الكلمة).
- أي نص عايز يتغير: عدّله في `voice-manifest.json` وأعد التوليد لنفس العنصر بـ`--only`.
- الملفات القديمة (Piper) هتتستبدل. النسخة الحالية محفوظة في جيت هب (كوميت 8fc5eb4) لو احتجنا نرجع.

## فحص الجودة بعد التوليد
- `python3 tools/verify-voice.py` — وجود الملفات ومددها.
- فحص السمع: `tools read --file-path <mp3>` بيرجّع نص اللي اتقال، فبنقارنه بالنص المطلوب.
  عيّنة ١٥-٢٠ عنصر (حروف + حركات + فونيكس + تشجيع) كافية لكشف أي نطق غلط.
- أضعف عناصر متوقعة: مقاطع المد (`md1..md3` فيها «بااااا» ممدودة) — لو طلعت غلط، عدّل النص وأعد التوليد بـ`--only`.
- `tools/publish.sh "..."` — بيرفع على جيت هب ويزوّد رقم كاش `sw.js` تلقائياً (محتاج GITHUB_TOKEN مؤقت).
