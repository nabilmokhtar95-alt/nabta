# صور ألعاب المتجر

- الصورة الأساسية لكل لعبة (`toys/<id>.webp`): مقصوصة بـ BiRefNet ومحطوطة على خلفية ساتان بيج واحدة لكل الألعاب، من غير ظل.
- صور المعرض (`toys/p/<id>.webp`): الصور الحقيقية زي ما هي بخلفيتها، من غير قص.

لعبة جديدة:
1. `pip install rembg onnxruntime` (أول مرة بس، والموديل بيتحمّل لوحده)
2. `python3 dev/photos/cut.py صورة.jpg /tmp/<id>.png` (القص)
3. `python3 dev/photos/comp.py /tmp/<id>.png toys/<id>.webp` (الخلفية البيج)
4. احفظ الصورة الأصلية في `toys/p/<id>.webp`، وفي `products.js` خلي `imgs:['toys/<id>.webp','toys/p/<id>.webp']`
5. `python3 dev/thumbs.py`
