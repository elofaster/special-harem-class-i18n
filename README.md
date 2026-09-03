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

[![Release](https://img.shields.io/badge/RELEASE-v0.2.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

The mod translates **Special Harem Class** into 11 languages. The language is picked right
in the game — on a separate screen with flag tiles; it applies instantly and can be changed
anytime. The game itself is not included.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="docs/assets/btn_download.en.png" width="420" alt="Download latest release"></a>
<a href="https://discord.gg/FXsWMq9Rv7"><img src="docs/assets/btn_discord.en.png" width="533" alt="Join our Discord"></a>

## 💰 Support the translations · Order a translation of any game

If you enjoy this translation, you can support the project with a crypto donation. You can also **order a translation of any game** for a donation **from $20**.

📧 Orders & contact: [novokex@gmail.com](mailto:novokex@gmail.com)

| Coin | Network | Address |
| :---: | :---: | :--- |
| **USDT** | TON | `UQDweoL-JmiDeyVCxIybr9NsH-4Ojnw9zplipMRLZGafX3jd` |
| **USDT** | TRON (TRC-20) | `TKWAByL6koBMLt6XZoasqVc2zxEtiCGxWL` |
| **USDT** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDT** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |
| **USDC** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDC** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |

<img src="docs/assets/shot.png" alt="game screenshot" width="920">

</div>

<img src="docs/assets/h_install.en.png" alt="Install" height="48">

1. Download `SpecialHaremClass-i18n-v0.2.0.zip` from the [releases page](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Extract the archive into the game folder — next to `SpecialHaremClass.exe`.
3. Start the game — the language picker opens on the main menu by itself. Pick a tile, confirm — it applies instantly.

Nothing else needs to be installed. Built for **Special Harem Class v0.4.6-part2c**.

It should end up like this:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← the game
├─ game/                      ┐
├─ _extract/                  │  from the archive
└─ README.txt                 ┘
```

<details>
<summary>Switching languages later</summary>
<br>

The button with the current language in the main menu (bottom left) or the **L** key opens the same screen. Switching is instant; English is just another tile.

</details>

<br>

<img src="docs/assets/h_about.en.png" alt="About the translation" height="48">

All 11 languages were translated by **Claude Opus 4.8** (Anthropic) — in full, from the interface to the scenes.

The translation was not done line by line: the model sees the whole scene, so the dialogue keeps each character's voice. Opus 4.8 is Anthropic's flagship model and one of the strongest translators today.

<br>

<img src="docs/assets/h_fix.en.png" alt="If something went wrong" height="48">

<details>
<summary>The language picker didn't appear</summary>
<br>

It opens on the main menu; later use the bottom-left button or the **L** key. If they're missing, the archive went to the wrong place: the `game/` folder from the archive must merge into the game folder next to `SpecialHaremClass.exe`.

</details>
<details>
<summary>The game text is still English</summary>
<br>

Make sure the archive contents landed in the game folder (`game/` and `_extract/` next to the exe) and restart the game.

</details>
<details>
<summary>Squares instead of Japanese or Korean</summary>
<br>

The bundled fonts didn't land in `game/`. Re-extract the archive — into the game folder, not next to it.

</details>
<details>
<summary>The game updated and the translation broke</summary>
<br>

The translation targets v0.4.6-part2c. After a game update, run your installer again; new lines stay English until the mod is updated.

</details>

<br>

<img src="docs/assets/h_translators.en.png" alt="For translators" height="48">

The translation strings are plain JSON in [`mod/_extract/strings/`](mod/_extract/strings): the key is the English line, the value is the translation. After an edit, restart the game and it picks the fix up.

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
