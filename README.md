# Pop art quotidiana

Ogni giorno una nuova pop art originale, senza testi: città surreali cyberpunk in colori pastello, come panorama continuo in un carosello di 3 immagini su @magrinicristian.

- `art/AAAA-MM-GG.svg` — sorgente: panorama 3240×1350 a colori diretti dal 2026-12-31; prima, segnaposto di colore
- `art/AAAA-MM-GG.json` — soggetto, tecnica, stile, palette e didascalia
- `images/AAAA-MM-GG/1.jpg … 3.jpg` — JPEG del carosello: 1080×1350 (4:5) dal 2026-10-01, 1080×1080 prima
- `reels/AAAA-MM-GG.mp4` — Reel 1080×1920, 11 s, dal 2026-10-23 al 2026-12-27 (archivio)
- `tools/render.py` — `python3 tools/render.py art/X.svg art/X.json images/X`
- `tools/reel.py` — `python3 tools/reel.py art/X.svg art/X.json reels/X.mp4` (non più usato)
- `tools/esempio_panorama.py` — opera di riferimento e attrezzi di disegno
- `PROCEDURA.md` — stile e passi di ogni giorno
- Pubblicazione: scenario Make "Pop art quotidiana → Instagram @magrinicristian" (6457518, input `date`, `caption`)
