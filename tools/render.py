#!/usr/bin/env python3
"""Rende una pop art SVG nelle 3 immagini JPEG di un carosello Instagram.

PANORAMA (dal 2026-12-31): SVG 3240x1350 con colori diretti, tagliato in 3 tavole
contigue da 1080x1350. Il JSON non ha bisogno di "palettes". Scrive anche
panorama.jpg (vista d'insieme ridotta, solo per il controllo).

TRE PALETTE (formato precedente): SVG largo 1080 con segnaposto di colore.

Uso: python3 tools/render.py art/AAAA-MM-GG.svg art/AAAA-MM-GG.json images/AAAA-MM-GG
- l'SVG usa segnaposto {{BG}}, {{DOT}}, {{C1}}, {{C2}}, {{C3}}, {{INK}}
- il JSON contiene {"palettes": [ {BG,DOT,C1,C2,C3,INK}, x3 ]}
- formato preso da width/height dell'SVG: dal 2026-10-01 è 1080x1350 (4:5 verticale);
  le pop art precedenti restano 1080x1080
Scrive 1.jpg, 2.jpg, 3.jpg (JPEG < 8 MB) nella cartella di output.
"""
import io, json, os, re, sys
import cairosvg
from PIL import Image

svg_path, pal_path, out_dir = sys.argv[1:4]
tpl = open(svg_path, encoding="utf-8").read()

root = re.search(r"<svg\b[^>]*>", tpl).group(0)
w = int(float(re.search(r'\bwidth="([\d.]+)', root).group(1)))
h = int(float(re.search(r'\bheight="([\d.]+)', root).group(1)))


def save(img, path):
    img.save(path, "JPEG", quality=92, optimize=True)
    size = os.path.getsize(path)
    if size > 8 * 1024 * 1024:
        sys.exit("%s supera 8 MB" % path)
    print(path, img.size, size)


if (w, h) == (3240, 1350):
    if "{{" in tpl:
        sys.exit("il panorama usa colori diretti, non segnaposto")
    if re.search(r"<(text|image)\b", tpl):
        sys.exit("testo e immagini esterne non sono ammessi")
    os.makedirs(out_dir, exist_ok=True)
    png = cairosvg.svg2png(bytestring=tpl.encode(), output_width=w, output_height=h)
    pano = Image.open(io.BytesIO(png)).convert("RGB")
    for i in range(3):
        save(pano.crop((i * 1080, 0, (i + 1) * 1080, 1350)), os.path.join(out_dir, "%d.jpg" % (i + 1)))
    save(pano.resize((1620, 675), Image.LANCZOS), os.path.join(out_dir, "panorama.jpg"))
    sys.exit(0)

palettes = json.load(open(pal_path, encoding="utf-8"))["palettes"]
if len(palettes) != 3:
    sys.exit("servono esattamente 3 palette")
if not 0.8 <= w / h <= 1.91:
    sys.exit("proporzioni %dx%d fuori dal range Instagram 4:5 – 1.91:1" % (w, h))
if w != 1080:
    sys.exit("la larghezza deve essere 1080 px")

os.makedirs(out_dir, exist_ok=True)
for i, pal in enumerate(palettes, 1):
    svg = tpl
    for k, v in pal.items():
        svg = svg.replace("{{%s}}" % k, v)
    if "{{" in svg:
        sys.exit("segnaposto non sostituito nella palette %d" % i)
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=w, output_height=h)
    img = Image.open(io.BytesIO(png)).convert("RGB")
    save(img, os.path.join(out_dir, "%d.jpg" % i))
