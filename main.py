import os

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT], [MATERIAL/COLOR/FINISH], centered, 70% of frame, on [BACKGROUND: seamless matte ___], [ANGLE: eye-level / 45° three-quarter / flat-lay], [LENS: 85mm f/8 / 100mm macro], [LIGHTING: softbox left, fill right, rim behind], [STYLE: clean premium / warm lifestyle], [PROP: one ___ or none], true color, tack-sharp, soft shadow, square crop. Avoid hands, added text, logos, clutter, glare, distortion, duplicates.
EXAMPLE: Studio e-commerce photo of an amber-glass soy candle, cream label, black lid beside it, centered, 70% of frame, on seamless warm-white backdrop, 45° three-quarter, 85mm f/8, softbox left, fill right, rim behind, clean premium, one eucalyptus sprig, true color, tack-sharp label, soft shadow, square crop."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
