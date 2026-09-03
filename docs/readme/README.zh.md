<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
[<kbd> Українська </kbd>](README.uk.md)
[<kbd> Deutsch </kbd>](README.de.md)
[<kbd> Español </kbd>](README.es.md)
[<kbd> Français </kbd>](README.fr.md)
[<kbd> Polski </kbd>](README.pl.md)
[<kbd> Português </kbd>](README.pt.md)
[<kbd> Türkçe </kbd>](README.tr.md)
<kbd> ● 中文 </kbd>
[<kbd> 日本語 </kbd>](README.ja.md)
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.2.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

本模组将 **Special Harem Class** 翻译成 11 种语言。语言直接在游戏里选择——
独立的旗帜方块界面；立即生效，随时可换。游戏本体不包含在内。

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.zh.png" width="420" alt="下载最新版本"></a>
<a href="https://discord.gg/FXsWMq9Rv7"><img src="../assets/btn_discord.zh.png" width="524" alt="加入我们的 Discord"></a>

## 💰 支持翻译 · 定制任意游戏的翻译

喜欢这个翻译？欢迎通过加密货币捐助支持本项目。你也可以以 **20 美元起**的捐助**定制任意游戏的翻译**。

📧 定制与联系：[novokex@gmail.com](mailto:novokex@gmail.com)

| 币种 | 网络 | 地址 |
| :---: | :---: | :--- |
| **USDT** | TON | `UQDweoL-JmiDeyVCxIybr9NsH-4Ojnw9zplipMRLZGafX3jd` |
| **USDT** | TRON (TRC-20) | `TKWAByL6koBMLt6XZoasqVc2zxEtiCGxWL` |
| **USDT** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDT** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |
| **USDC** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDC** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |

<img src="../assets/shot.png" alt="游戏截图" width="920">

</div>

<img src="../assets/h_install.zh.png" alt="安装" height="48">

1. 从[发布页](https://github.com/elofaster/special-harem-class-i18n/releases/latest)下载 `SpecialHaremClass-i18n-v0.2.0.zip`。
2. 把压缩包解压到游戏目录——`SpecialHaremClass.exe` 所在的位置。
3. 启动游戏——主菜单会自动弹出语言选择。点方块、确认——立即生效。

无需安装任何额外软件。适配 **Special Harem Class v0.4.6-part2c**。

解压后应该是这样：

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← 游戏本体
├─ game/                      ┐
├─ _extract/                  │  来自压缩包
└─ README.txt                 ┘
```

<details>
<summary>之后如何换语言</summary>
<br>

主菜单左下角的当前语言按钮或 **L** 键都会打开同一界面。切换是即时的；英文也只是其中一个方块。

</details>

<br>

<img src="../assets/h_about.zh.png" alt="关于翻译" height="48">

全部 11 种语言均由 **Claude Opus 4.8**（Anthropic）翻译——从界面到剧情场景，完整覆盖。

翻译不是逐行进行的：模型能看到整个场景，因此台词保留了每个角色的语气。Opus 4.8 是 Anthropic 的旗舰模型，也是当今最强的翻译模型之一。

<br>

<img src="../assets/h_fix.zh.png" alt="遇到问题时" height="48">

<details>
<summary>语言选择没有出现</summary>
<br>

它会在主菜单弹出；之后用左下角按钮或 **L** 键。如果都没有，说明压缩包解压错了位置：压缩包里的 `game/` 文件夹必须与 `SpecialHaremClass.exe` 旁的游戏目录合并。

</details>
<details>
<summary>游戏文字仍是英文</summary>
<br>

确认压缩包内容已进入游戏目录（`game/` 和 `_extract/` 与 exe 同级），然后重启游戏。

</details>
<details>
<summary>日文或韩文显示为方块</summary>
<br>

随附字体没有进入 `game/`。重新解压——解到游戏目录里，而不是旁边。

</details>
<details>
<summary>游戏更新后翻译失效</summary>
<br>

翻译适配 v0.4.6-part2c。游戏更新后重新运行你的安装器；新增文本在模组更新前保持英文。

</details>

<br>

<img src="../assets/h_translators.zh.png" alt="致翻译者" height="48">

翻译文本是 [`mod/_extract/strings/`](../../mod/_extract/strings) 里的纯 JSON：键为英文原文，值为译文。修改后重启游戏即可生效。

欢迎提交 Pull Request。

<img src="../assets/h_game.zh.png" alt="关于游戏" height="48">

**Special Harem Class** 由 **kagetodev** 开发——本模组只包含翻译，不含游戏本体。

如果这份翻译帮到了你，请支持开发者：购买游戏并留下评价。

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.zh.png" alt="点个星标" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

随附字体 — Noto Sans JP/KR（SIL OFL）。

与游戏作者无关。

</div>
