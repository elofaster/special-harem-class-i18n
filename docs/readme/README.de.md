<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
[<kbd> Українська </kbd>](README.uk.md)
<kbd> ● Deutsch </kbd>
[<kbd> Español </kbd>](README.es.md)
[<kbd> Français </kbd>](README.fr.md)
[<kbd> Polski </kbd>](README.pl.md)
[<kbd> Português </kbd>](README.pt.md)
[<kbd> Türkçe </kbd>](README.tr.md)
[<kbd> 中文 </kbd>](README.zh.md)
[<kbd> 日本語 </kbd>](README.ja.md)
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

Der Mod übersetzt **Special Harem Class** in 11 Sprachen. Eine Sprache wird per Installer
aus dem Archiv gesetzt — `INSTALL_GERMAN.bat` und ebenso für die anderen; das Original bringt
`INSTALL_ENGLISH.bat` jederzeit zurück. Das Spiel selbst ist nicht enthalten.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.de.png" width="420" alt="Neueste Version herunterladen"></a>

<img src="../assets/shot.png" alt="Spiel-Screenshot" width="920">

</div>

<img src="../assets/h_install.de.png" alt="Installation" height="48">

1. Lade `SpecialHaremClass-i18n-v0.1.0.zip` von der [Releases-Seite](https://github.com/elofaster/special-harem-class-i18n/releases/latest) herunter.
2. Entpacke das Archiv in den Spielordner — dorthin, wo `SpecialHaremClass.exe` liegt.
3. Starte den Installer deiner Sprache — z. B. `INSTALL_GERMAN.bat` —, warte auf `Done` und starte das Spiel komplett neu.

Benötigt [Python 3](https://www.python.org/downloads/) — beim Setup „Add python.exe to PATH“ ankreuzen. Gebaut für **Special Harem Class v0.4.6-part2c**.

So sollte es aussehen:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← das Spiel
├─ INSTALL_GERMAN.bat         ┐
├─ INSTALL_LANGUAGE.bat       │  aus dem Archiv
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Sprache wechseln oder zurück zu Englisch</summary>
<br>

Starte einen anderen `INSTALL_*.bat` — wechseln geht beliebig oft. `INSTALL_ENGLISH.bat` stellt das Original wieder her, `INSTALL_LANGUAGE.bat` öffnet ein Menü mit allen verfügbaren Sprachen.

</details>

<br>

<img src="../assets/h_about.de.png" alt="Über die Übersetzung" height="48">

Alle 11 Sprachen wurden von **Claude Opus 4.8** (Anthropic) übersetzt — vollständig, vom Interface bis zu den Szenen.

Übersetzt wurde nicht Zeile für Zeile: Das Modell sieht die ganze Szene, daher behalten die Dialoge die Stimme jeder Figur. Opus 4.8 ist Anthropics Flaggschiff-Modell und derzeit eines der stärksten für Übersetzungen.

<br>

<img src="../assets/h_fix.de.png" alt="Wenn etwas schiefgeht" height="48">

<details>
<summary>Der Installer meldet FAILED oder schließt sich sofort</summary>
<br>

Python wurde nicht gefunden. Installiere [Python 3](https://www.python.org/downloads/), kreuze „Add python.exe to PATH“ an und starte den Installer erneut.

</details>
<details>
<summary>Der Spieltext ist immer noch Englisch</summary>
<br>

Das Spiel war während der Installation geöffnet. Schließe es vollständig, führe den Installer erneut aus und starte erst dann das Spiel.

</details>
<details>
<summary>Kästchen statt Japanisch oder Koreanisch</summary>
<br>

Das Archiv wurde in den falschen Ordner entpackt. Prüfe, dass `_tools/` und `game/` neben `SpecialHaremClass.exe` liegen, und starte den Installer erneut.

</details>
<details>
<summary>Das Spiel wurde aktualisiert und die Übersetzung ist weg</summary>
<br>

Die Übersetzung zielt auf v0.4.6-part2c. Nach einem Spiel-Update den Installer erneut ausführen; neue Zeilen bleiben Englisch, bis der Mod aktualisiert wird.

</details>

<br>

<img src="../assets/h_translators.de.png" alt="Für Übersetzer" height="48">

Die Übersetzungszeilen sind einfache JSON-Dateien in [`mod/_extract/strings/`](../../mod/_extract/strings): Schlüssel ist die englische Zeile, Wert die Übersetzung. Nach einer Änderung deinen `INSTALL_*.bat` erneut ausführen — die Korrektur landet im Spiel.

Pull Requests sind willkommen.

<img src="../assets/h_game.de.png" alt="Das Spiel" height="48">

**Special Harem Class** stammt von **kagetodev** — der Mod enthält nur die Übersetzung, das Spiel selbst ist nicht dabei.

Wenn dir die Übersetzung geholfen hat, unterstütze den Entwickler: kauf das Spiel und hinterlasse eine Bewertung.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.de.png" alt="Stern dalassen" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Mitgelieferte Schriften — Noto Sans JP/KR (SIL OFL).

Nicht mit dem Autor des Spiels verbunden.

</div>
