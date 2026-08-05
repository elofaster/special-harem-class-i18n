<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
[<kbd> Українська </kbd>](README.uk.md)
[<kbd> Deutsch </kbd>](README.de.md)
[<kbd> Español </kbd>](README.es.md)
<kbd> ● Français </kbd>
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

Le mod traduit **Special Harem Class** en 11 langues. Une langue s'applique via un installateur
de l'archive — `INSTALL_FRENCH.bat` et de même pour les autres ; l'original revient à tout moment
avec `INSTALL_ENGLISH.bat`. Le jeu lui-même n'est pas inclus.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.fr.png" width="420" alt="Télécharger la dernière version"></a>

<img src="../assets/shot.png" alt="capture du jeu" width="920">

</div>

<img src="../assets/h_install.fr.png" alt="Installation" height="48">

1. Téléchargez `SpecialHaremClass-i18n-v0.1.0.zip` depuis la [page des releases](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Extrayez l'archive dans le dossier du jeu — là où se trouve `SpecialHaremClass.exe`.
3. Lancez l'installateur de votre langue — par exemple `INSTALL_FRENCH.bat` —, attendez `Done` et redémarrez complètement le jeu.

Nécessite [Python 3](https://www.python.org/downloads/) — cochez « Add python.exe to PATH » à l'installation. Conçu pour **Special Harem Class v0.4.6-part2c**.

Vous devriez obtenir ceci :

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← le jeu
├─ INSTALL_FRENCH.bat         ┐
├─ INSTALL_LANGUAGE.bat       │  de l'archive
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Changer de langue ou revenir à l'anglais</summary>
<br>

Lancez un autre `INSTALL_*.bat` — vous pouvez changer autant de fois que vous voulez. `INSTALL_ENGLISH.bat` restaure l'original, `INSTALL_LANGUAGE.bat` ouvre un menu avec toutes les langues disponibles.

</details>

<br>

<img src="../assets/h_about.fr.png" alt="À propos de la traduction" height="48">

Les 11 langues ont été traduites par **Claude Opus 4.8** (Anthropic) — intégralement, de l'interface aux scènes.

La traduction ne s'est pas faite ligne par ligne : le modèle voit la scène entière, les répliques gardent donc la voix de chaque personnage. Opus 4.8 est le modèle phare d'Anthropic et l'un des plus forts en traduction aujourd'hui.

<br>

<img src="../assets/h_fix.fr.png" alt="Si quelque chose cloche" height="48">

<details>
<summary>L'installateur affiche FAILED ou se ferme aussitôt</summary>
<br>

Python est introuvable. Installez [Python 3](https://www.python.org/downloads/), cochez « Add python.exe to PATH », puis relancez l'installateur.

</details>
<details>
<summary>Le texte du jeu est resté en anglais</summary>
<br>

Le jeu était ouvert pendant l'installation. Fermez-le complètement, relancez l'installateur, puis seulement le jeu.

</details>
<details>
<summary>Des carrés à la place du japonais ou du coréen</summary>
<br>

L'archive a été extraite au mauvais endroit. Vérifiez que `_tools/` et `game/` sont à côté de `SpecialHaremClass.exe`, puis relancez l'installateur.

</details>
<details>
<summary>Le jeu s'est mis à jour et la traduction a sauté</summary>
<br>

La traduction vise v0.4.6-part2c. Après une mise à jour du jeu, relancez votre installateur ; les nouvelles lignes restent en anglais jusqu'à la mise à jour du mod.

</details>

<br>

<img src="../assets/h_translators.fr.png" alt="Pour les traducteurs" height="48">

Les chaînes de traduction sont de simples JSON dans [`mod/_extract/strings/`](../../mod/_extract/strings) : la clé est la ligne anglaise, la valeur la traduction. Après une correction, relancez votre `INSTALL_*.bat` et elle arrive dans le jeu.

Les pull requests sont les bienvenues.

<img src="../assets/h_game.fr.png" alt="Le jeu" height="48">

**Special Harem Class** est développé par **kagetodev** — le mod ne contient que la traduction, le jeu n'est pas inclus.

Si la traduction vous a été utile, soutenez le développeur : achetez le jeu et laissez un avis.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.fr.png" alt="Laisser une étoile" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Polices incluses — Noto Sans JP/KR (SIL OFL).

Sans lien avec l'auteur du jeu.

</div>
