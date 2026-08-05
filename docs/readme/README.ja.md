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
[<kbd> 中文 </kbd>](README.zh.md)
<kbd> ● 日本語 </kbd>
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

この MOD は **Special Harem Class** を 11 言語に翻訳します。言語はアーカイブ内のインストーラで適用 —
日本語は `INSTALL_JAPANESE.bat`。`INSTALL_ENGLISH.bat` でいつでも原文に戻せます。ゲーム本体は含まれません。

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.ja.png" width="420" alt="最新リリースをダウンロード"></a>

<img src="../assets/shot.png" alt="ゲームのスクリーンショット" width="920">

</div>

<img src="../assets/h_install.ja.png" alt="インストール" height="48">

1. [リリースページ](https://github.com/elofaster/special-harem-class-i18n/releases/latest)から `SpecialHaremClass-i18n-v0.1.0.zip` をダウンロード。
2. アーカイブをゲームフォルダ（`SpecialHaremClass.exe` のある場所）に展開。
3. 自分の言語のインストーラを実行 — 例: `INSTALL_JAPANESE.bat`。`Done` が出たらゲームを完全に再起動します。

[Python 3](https://www.python.org/downloads/) が必要です — セットアップ時に「Add python.exe to PATH」にチェック。対象: **Special Harem Class v0.4.6-part2c**。

こうなっていれば OK:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← ゲーム本体
├─ INSTALL_JAPANESE.bat       ┐
├─ INSTALL_LANGUAGE.bat       │  アーカイブから
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>言語の切り替え・英語に戻す</summary>
<br>

別の `INSTALL_*.bat` を実行するだけ — 何度でも切り替えられます。`INSTALL_ENGLISH.bat` は原文を復元し、`INSTALL_LANGUAGE.bat` は利用可能な全言語のメニューを開きます。

</details>

<br>

<img src="../assets/h_about.ja.png" alt="翻訳について" height="48">

11 言語すべてを **Claude Opus 4.8**（Anthropic）が翻訳 — インターフェースからシーンまで完全翻訳。

翻訳は一行ずつではありません: モデルはシーン全体を見るため、セリフは各キャラクターの声を保ちます。Opus 4.8 は Anthropic のフラッグシップモデルで、現在もっとも翻訳に強いモデルのひとつです。

<br>

<img src="../assets/h_fix.ja.png" alt="うまくいかないときは" height="48">

<details>
<summary>インストーラが FAILED と出る・すぐ閉じる</summary>
<br>

Python が見つかりません。[Python 3](https://www.python.org/downloads/) をインストールし、「Add python.exe to PATH」にチェックを入れてから、もう一度実行してください。

</details>
<details>
<summary>ゲームの文章が英語のまま</summary>
<br>

インストール中にゲームが起動していました。完全に終了させ、インストーラを再実行してからゲームを起動してください。

</details>
<details>
<summary>日本語や韓国語が四角に化ける</summary>
<br>

アーカイブの展開先が違います。`_tools/` と `game/` が `SpecialHaremClass.exe` の隣にあるか確認し、インストーラを再実行してください。

</details>
<details>
<summary>ゲーム更新後に翻訳が消えた</summary>
<br>

翻訳は v0.4.6-part2c 向けです。ゲーム更新後にインストーラを再実行してください。新規の行は MOD が更新されるまで英語のままです。

</details>

<br>

<img src="../assets/h_translators.ja.png" alt="翻訳者の方へ" height="48">

翻訳データは [`mod/_extract/strings/`](../../mod/_extract/strings) のただの JSON です: キーが英語原文、値が訳文。編集後に自分の `INSTALL_*.bat` を再実行すれば修正がゲームに反映されます。

Pull Request 歓迎です。

<img src="../assets/h_game.ja.png" alt="ゲームについて" height="48">

**Special Harem Class** は **kagetodev** の作品です — この MOD に含まれるのは翻訳のみで、ゲーム本体は含まれません。

翻訳が役に立ったら、開発者を応援してください: ゲームを購入してレビューを残しましょう。

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.ja.png" alt="スターを残す" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

同梱フォント — Noto Sans JP/KR（SIL OFL）。

ゲーム作者とは無関係です。

</div>
