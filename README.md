<div align="center">

<img src="docs/assets/banner.png" alt="Special Harem Class — i18n" width="920">

<kbd> ● English </kbd>
[<kbd> Русский </kbd>](docs/readme/README.ru.md)
[<kbd> Українська </kbd>](docs/readme/README.uk.md)
[<kbd> Deutsch </kbd>](docs/readme/README.de.md)
[<kbd> Español </kbd>](docs/readme/README.es.md)
[<kbd> Français </kbd>](docs/readme/README.fr.md)
[<kbd> Polski </kbd>](docs/readme/README.pl.md)
[<kbd> Português </kbd>](docs/readme/README.pt.md)
[<kbd> Türkçe </kbd>](docs/readme/README.tr.md)
[<kbd> 中文 </kbd>](docs/readme/README.zh.md)
[<kbd> 日本語 </kbd>](docs/readme/README.ja.md)
[<kbd> 한국어 </kbd>](docs/readme/README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

The mod translates **Special Harem Class** into 11 languages. A language is applied by an
installer from the archive — `INSTALL_LANGUAGE.bat` opens a menu with all of them; the original
comes back anytime with `INSTALL_ENGLISH.bat`. The game itself is not included.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="docs/assets/btn_download.en.png" width="420" alt="Download latest release"></a>

<img src="docs/assets/shot.png" alt="game screenshot" width="920">

</div>

<img src="docs/assets/h_install.en.png" alt="Install" height="48">

1. Download `SpecialHaremClass-i18n-v0.1.0.zip` from the [releases page](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Extract the archive into the game folder — next to `SpecialHaremClass.exe`.
3. Run the installer for your language — e.g. `INSTALL_LANGUAGE.bat` for a menu — wait for `Done` and fully restart the game.

Requires [Python 3](https://www.python.org/downloads/) — tick “Add python.exe to PATH” during setup. Built for **Special Harem Class v0.4.6-part2c**.

It should end up like this:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← the game
├─ INSTALL_LANGUAGE.bat       ┐
├─ INSTALL_ENGLISH.bat        │  from the archive
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Switching languages or going back to English</summary>
<br>

Run another `INSTALL_*.bat` — you can switch as many times as you like. `INSTALL_ENGLISH.bat` restores the original, `INSTALL_LANGUAGE.bat` opens a menu with every available language.

</details>

<br>

<img src="docs/assets/h_about.en.png" alt="About the translation" height="48">

All 11 languages were translated by **Claude Opus 4.8** (Anthropic) — in full, from the interface to the scenes.

The translation was not done line by line: the model sees the whole scene, so the dialogue keeps each character's voice. Opus 4.8 is Anthropic's flagship model and one of the strongest translators today.

<br>

<img src="docs/assets/h_fix.en.png" alt="If something went wrong" height="48">

<details>
<summary>The installer says FAILED or closes instantly</summary>
<br>

Python was not found. Install [Python 3](https://www.python.org/downloads/), tick “Add python.exe to PATH” during setup, then run the installer again.

</details>
<details>
<summary>The game text is still English</summary>
<br>

The game was open during the install. Close it completely, run the installer again, and only then start the game.

</details>
<details>
<summary>Squares instead of Japanese or Korean</summary>
<br>

The archive was extracted into the wrong folder. Make sure `_tools/` and `game/` sit next to `SpecialHaremClass.exe`, then run the installer again.

</details>
<details>
<summary>The game updated and the translation broke</summary>
<br>

The translation targets v0.4.6-part2c. After a game update, run your installer again; new lines stay English until the mod is updated.

</details>

<br>

<img src="docs/assets/h_translators.en.png" alt="For translators" height="48">

The translation strings are plain JSON in [`mod/_extract/strings/`](mod/_extract/strings): the key is the English line, the value is the translation. After an edit, run your `INSTALL_*.bat` again and the fix lands in the game.

Pull requests are welcome.

<img src="docs/assets/h_game.en.png" alt="The game" height="48">

**Special Harem Class** is made by **kagetodev** — the mod contains the translation only, the game itself is not included.

If the translation was useful to you, support the developer: buy the game and leave a review.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="docs/assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="docs/assets/star.en.png" alt="Leave a star" width="720"></a>

<a href="https://github.com/elofaster"><img src="docs/assets/sign.png" alt="elofaster" height="66"></a>

Bundled fonts — Noto Sans JP/KR (SIL OFL).

Not affiliated with the game's author.

</div>
