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

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

本模组将 **Special Harem Class** 翻译成 11 种语言。语言由压缩包里的安装器写入 —
中文对应 `INSTALL_CHINESE.bat`；随时可用 `INSTALL_ENGLISH.bat` 恢复原文。游戏本体不包含在内。

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.zh.png" width="420" alt="下载最新版本"></a>

<img src="../assets/shot.png" alt="游戏截图" width="920">

</div>

<img src="../assets/h_install.zh.png" alt="安装" height="48">

1. 从[发布页](https://github.com/elofaster/special-harem-class-i18n/releases/latest)下载 `SpecialHaremClass-i18n-v0.1.0.zip`。
2. 把压缩包解压到游戏目录——`SpecialHaremClass.exe` 所在的位置。
3. 运行你的语言安装器——例如 `INSTALL_CHINESE.bat`——等待出现 `Done`，然后完全重启游戏。

需要安装 [Python 3](https://www.python.org/downloads/)——安装时勾选 “Add python.exe to PATH”。适配 **Special Harem Class v0.4.6-part2c**。

解压后应该是这样：

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← 游戏本体
├─ INSTALL_CHINESE.bat        ┐
├─ INSTALL_LANGUAGE.bat       │  来自压缩包
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>切换语言或恢复英文</summary>
<br>

运行另一个 `INSTALL_*.bat` 即可——想换多少次都行。`INSTALL_ENGLISH.bat` 恢复原版，`INSTALL_LANGUAGE.bat` 打开包含全部可用语言的菜单。

</details>

<br>

<img src="../assets/h_about.zh.png" alt="关于翻译" height="48">

全部 11 种语言均由 **Claude Opus 4.8**（Anthropic）翻译——从界面到剧情场景，完整覆盖。

翻译不是逐行进行的：模型能看到整个场景，因此台词保留了每个角色的语气。Opus 4.8 是 Anthropic 的旗舰模型，也是当今最强的翻译模型之一。

<br>

<img src="../assets/h_fix.zh.png" alt="遇到问题时" height="48">

<details>
<summary>安装器显示 FAILED 或窗口立即关闭</summary>
<br>

未找到 Python。安装 [Python 3](https://www.python.org/downloads/)，安装时勾选 “Add python.exe to PATH”，然后重新运行安装器。

</details>
<details>
<summary>游戏文字仍是英文</summary>
<br>

安装时游戏处于打开状态。彻底关闭游戏，重新运行安装器，然后再启动游戏。

</details>
<details>
<summary>日文或韩文显示为方块</summary>
<br>

压缩包解压位置不对。确认 `_tools/` 和 `game/` 与 `SpecialHaremClass.exe` 同级，然后重新运行安装器。

</details>
<details>
<summary>游戏更新后翻译失效</summary>
<br>

翻译适配 v0.4.6-part2c。游戏更新后重新运行你的安装器；新增文本在模组更新前保持英文。

</details>

<br>

<img src="../assets/h_translators.zh.png" alt="致翻译者" height="48">

翻译文本是 [`mod/_extract/strings/`](../../mod/_extract/strings) 里的纯 JSON：键为英文原文，值为译文。修改后重新运行你的 `INSTALL_*.bat`，改动即进入游戏。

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
