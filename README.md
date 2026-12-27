# Golden Gate Berlin – Website

Neue Website für den Club Golden Gate Berlin. Statische Seite (HTML, CSS, JavaScript), ohne Build-Tool.

## Finale Seite

`final/` ist die Version zum Hochladen auf den Server:

- `final/index.html` – die Seite (Hero mit Logo-Intro, Programm, Shop, Records, Kontakt, Footer, Admin)
- `final/assets/damast.jpg` – Tapete im Hintergrund
- `final/fonts/` – Unbounded (Logo-Schrift) und Kode Mono (Überschriften und Text), beide OFL-lizenziert
- `final/vorschau.html` – dieselbe Seite als eine einzige Datei (Bilder und Schriften eingebettet), z. B. zum Ansehen auf dem Handy

Logo-Animationen: Intro mit „bum bum“ (startet auch beim Klick aufs Logo oben links), leichtes Pulsieren, Neon-Flackern und alle 20 s ein Zerfall mit Neuaufbau.

## Admin (Prototyp)

Aufruf über `index.html#admin`. Demo-Passwort: `goldengate`. Die Events werden nur im Browser gespeichert (localStorage). Für den echten Betrieb braucht es ein Backend oder CMS, das Passwort ist im Quelltext sichtbar und schützt nichts.

## Varianten (Entwürfe)

- `varianten.html` – aktuelle Auswahl (M · Tapete, N · Wandfoto)
- `varianten-archiv.html` – ältere Entwürfe
- `variante-*.html`, `index.html` (Basis A · Raumschiff), `index-v1-clean.html`
- `schriften.html` – Schriftmuster
- `assets/`, `fonts/` – Bilder und Schriften der Varianten

## Werkzeuge

- `python3 tools/build.py` – erzeugt die `variante-*.html` aus `index.html` neu
- `python3 tools/bundle.py` – erzeugt `varianten.html` und `varianten-archiv.html`
- `python3 tools/inline.py` – erzeugt `final/vorschau.html` aus `final/index.html`

## Offen

- exaktes Logo aus der Illustrator-/Vektordatei
- Backend oder CMS für den Admin
- vollständige Rechtstexte (Impressum, Datenschutz)
- Katalognummer GGCR034/036 prüfen
- Bildrechte für die Fotos klären
