# Procedura quotidiana — pop art su Instagram @magrinicristian

Ogni giorno alle 18:30 circa (Europe/Rome) Claude inventa una nuova pop art e la pubblica su Instagram tramite Make come **carosello di 3 immagini che formano un panorama continuo**. Dal 2026-12-31 niente Reel, rubriche settimanali, ricorrenze obbligate, alberi di nodi, fasce sfalsate e contorni neri spessi.

## Stile (dal 2026-12-31)
- **Direzione:** surreale e onirica, in un futuro cyberpunk immaginario. Ogni opera ha almeno un'idea impossibile e leggibile subito (gravità invertita, scale assurde, interni ed esterni scambiati, edifici che si comportano da altro).
- **Soggetti:** città e architetture immaginarie. Tema libero: ogni giorno una sorpresa, con lo stile sempre riconoscibile. Variare molto luogo, punto di vista, ora del giorno, tipo di edifici ed elemento che attraversa le tavole.
- **Colori:** scuri e profondi, con **impronta maschile**. Fondi blu notte, petrolio, grafite, antracite; materiali acciaio, ruggine, rame, ottone, cuoio, verde bottiglia; luci ambra, arancio e ciano. Almeno il 60% dell'immagine scuro, con un forte punto luce per tavola perché resti leggibile in piccolo. Variare la dominante da un giorno all'altro. Niente pastello, rosa, lilla o menta.
- **Pois e retino:** il segno pop che resta. Retino a punti sfumato per ombre, cieli e superfici.
- **Forme:** squadrate, solide, industriali: volumi a due facce, tetti inclinati, diagonali, strutture meccaniche, veicoli spigolosi. Niente forme tenere o giocattolose, niente contorno nero spesso; linee sottili acciaio solo dove servono.
- **Cyberpunk:** neon, antenne, monorotaie, veicoli volanti, insegne con segni astratti.
- **Vietati:** testo, lettere, numeri, ideogrammi, loghi, marchi, personaggi, persone reali, simboli riconoscibili di prodotti (es. tasti di console), copie di opere, film o videogiochi esistenti.
- Soggetto, composizione e idea diversi da tutti quelli in `art/*.json`.

## Panorama continuo
- Un solo SVG `width="3240" height="1350" viewBox="0 0 3240 1350"`, colori diretti, tagliato a x=1080 e x=2160.
- Un elemento attraversa tutte e tre le tavole (strada, fiume, cavo, ponte...) e qualcosa supera ogni taglio, per invitare a scorrere.
- Ogni tavola funziona anche da sola e ha un proprio punto forte. La prima fa da copertina: idea chiara e soggetto ben visibile.
- La griglia del profilo taglia ~35 px per lato della prima tavola: lì niente di essenziale.
- `tools/esempio_panorama.py` contiene l'opera di riferimento e gli attrezzi di disegno: riusare gli attrezzi, mai la composizione.

## Didascalia
Campo `caption`, in italiano, tono **ironico**: 2–3 frasi brevi con umorismo asciutto sulla scena, una riga vuota, un breve invito a scorrere (sempre diverso), una riga vuota, 3–5 hashtag minuscoli senza accenti: sempre `#popart #popartitaliana #illustrazione`, più 1–2 legati alla scena. Mai nomi di artisti o marchi, mai battute su persone o gruppi.

## Passi
1. `pip install --break-system-packages -q -r requirements.txt`.
2. `D=AAAA-MM-GG` (Europe/Rome). Se `art/$D.json` ha `published` con `make_execution`, fermarsi. Se esiste ma non è pubblicato, passare al passo 7.
3. Scrivere `art/$D.svg` (meglio se generato con Python) e `art/$D.json` (`subject`, `technique`, `style`, `palette`, `caption`).
4. `python3 tools/render.py art/$D.svg art/$D.json images/$D` → 3 JPEG 1080×1350 più `panorama.jpg` di controllo.
5. Guardare panorama e 3 tavole: nessun testo, tagli continui, ogni tavola forte da sola. Correggere almeno una volta i punti deboli.
6. Commit e push su `main`.
7. Verificare le immagini: `https://raw.githubusercontent.com/magrinicristian/popart/main/images/$D/{1,2,3}.jpg`.
8. Carosello: scenario Make **6457518** con `{"date": D, "caption": <caption>}`, `responsive: true`.
9. Aggiungere al JSON `published: {at, make_execution}` e fare commit e push. Se un passo fallisce, leggere il dettaglio dell'esecuzione; riprovare una sola volta e solo se il post non è stato creato.
