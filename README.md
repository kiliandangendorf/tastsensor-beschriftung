# Schalter-Labels: Beschriftung für Gira Tastsensor 3 (3+2) selbst drucken

Beschriftungen für **Gira Tastsensor 3 und Tastsensor 3 Plus** (KNX) gestalten und platzsparend drucken: viele Labels nebeneinander
auf einem A4-Blatt, in exakter Größe. Läuft komplett im Browser, ohne Installation und ohne Server.

**➡️ [Direkt im Browser öffnen](https://kiliandangendorf.github.io/tastsensor-beschriftung/)**

1. [Seite öffnen](https://kiliandangendorf.github.io/tastsensor-beschriftung/) (oder `index.html` herunterladen und lokal nutzen, samt `.js`-Dateien), Feld anklicken, Symbol suchen oder Text eintippen
2. Anzahl einstellen, **PDF erzeugen**
3. Mit „Tatsächliche Größe“ / 100 % drucken. Die Kontrolllinie muss 50 mm lang sein

| Feld | Maß | pro A4 |
|---|---|---|
| 2er | 38 × 36 mm | 35 |
| 3er | 38 × 54 mm | 25 |

Passt zu den Beschriftungsfeldern der Wippensets 2fach Plus, 3fach, 5fach Plus (2+3, oft „3+2“ genannt) und
6fach (3+3). Das 5fach-Set braucht je ein 2er- und ein 3er-Feld, das 6fach-Set zwei 3er-Felder.
Die Maße stammen aus Giras Beschriftungsservice, am echten Schalter sind sie noch nicht geprüft: bitte erst ein Probeblatt drucken.
Kein offizielles Gira-Produkt; Gira ist eine Marke der Gira Giersiepen GmbH & Co. KG.

Der Stand wird im Browser gespeichert (Local Storage), „Sichern“ legt ihn als Datei ab.

## Lizenz

Eigener Code: MIT (`LICENSE`). Fremde Bestandteile:

- [Material Design Icons](https://pictogrammers.com/library/mdi/) 7.4.47, Apache 2.0 (`mdi-LICENSE.txt`, `LICENSE-APACHE-2.0.txt`), verändert; ohne die als
  „Brand / Logo“ markierten und einige weitere Markensymbole
- [pdf-lib](https://pdf-lib.js.org/) 1.17.1, MIT (`pdf-lib-LICENSE.md`)

<details>
<summary>Ich war's, Claude – Prompt für die nächste Session (aufklappen)</summary>

```text
Statische Web-App ohne Build-Schritt: index.html (Oberfläche + Logik), symbole.js (Daten), pdf-lib.min.js.
Für GitHub Pages gedacht (Branch main, root).

symbole.js nicht von Hand ändern: npm pack @mdi/svg, entpacken, dann
python3 werkzeug/symbole_bauen.py <paket> symbole.js (braucht fonttools). Dort stehen auch die Kategorien
und die deutschen Suchbegriffe. Format je Symbol: [x, y, Breite, Höhe, Pfad, englische Aliase], Raster 24.
Fallstrick: pdf-lib zeichnet den Pfadbefehl S direkt nach einem Bogen falsch, das Skript schreibt ihn um.

Maße: Wippenmitten 9,2 / 27,9 / 46,2 mm von oben, Symbole mittig in gleich breitem Platz (Häkchen aus: außen bündig), 3 mm Rand, 100 % = 12 pt,
Vorgabe 150 %. Strichstärke 70 % entspricht dem Strich der Gira-Symbole (1,4 statt 2 Einheiten), umgesetzt
als weiße Kontur über dem Symbol; unter 60 % verschwinden bei vielen Symbolen Details. Das 3er-Feld ist noch nicht am echten Schalter geprüft.

Regel: keine Symbole oder Schriften von Gira aufnehmen (urheberrechtlich geschützt), keine Markenlogos.
Auffindbarkeit: "Gira Tastsensor 3" und "3+2" sollen in Titel, Beschreibung und README stehen bleiben.
Repo: kiliandangendorf/tastsensor-beschriftung, Pages aus main/root, Lizenz MIT. Keine privaten Daten committen.
Offen: Probedruck. Ideen: mehrzeiliger Text, Symbol + Text in einem Feld.
Diese Datei bei Änderungen mitpflegen.
```

</details>
