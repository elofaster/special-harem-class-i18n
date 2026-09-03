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

[![Release](https://img.shields.io/badge/RELEASE-v0.2.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

この MOD は **Special Harem Class** を 11 言語に翻訳します。言語はゲーム内で直接選択 —
国旗タイルの専用画面で、即時反映・いつでも変更可能。ゲーム本体は含まれません。

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.ja.png" width="420" alt="最新リリースをダウンロード"></a>
<a href="https://discord.gg/FXsWMq9Rv7"><img src="../assets/btn_discord.ja.png" width="464" alt="Discord に参加"></a>

## 💰 翻訳を支援 · 好きなゲームの翻訳を依頼

この翻訳が気に入ったら、暗号資産の寄付でプロジェクトを支援できます。**20ドル以上**の寄付で**任意のゲームの翻訳**を依頼することも可能です。

📧 依頼・連絡先: [novokex@gmail.com](mailto:novokex@gmail.com)

| コイン | ネットワーク | アドレス |
| :---: | :---: | :--- |
| **USDT** | TON | `UQDweoL-JmiDeyVCxIybr9NsH-4Ojnw9zplipMRLZGafX3jd` |
| **USDT** | TRON (TRC-20) | `TKWAByL6koBMLt6XZoasqVc2zxEtiCGxWL` |
| **USDT** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDT** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |
| **USDC** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDC** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |

<img src="../assets/shot.png" alt="ゲームのスクリーンショット" width="920">

</div>

<img src="../assets/h_install.ja.png" alt="インストール" height="48">

1. [リリースページ](https://github.com/elofaster/special-harem-class-i18n/releases/latest)から `SpecialHaremClass-i18n-v0.2.0.zip` をダウンロード。
2. アーカイブをゲームフォルダ（`SpecialHaremClass.exe` のある場所）に展開。
3. ゲームを起動 — メインメニューで言語選択が自動で開きます。タイルを選んで決定 — 即座に反映されます。

追加のインストールは一切不要です。対象: **Special Harem Class v0.4.6-part2c**。

こうなっていれば OK:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← ゲーム本体
├─ game/                      ┐
├─ _extract/                  │  アーカイブから
└─ README.txt                 ┘
```

<details>
<summary>あとから言語を変える</summary>
<br>

メインメニュー左下の言語ボタン、または **L** キーで同じ画面が開きます。切り替えは即時。英語もただのタイルの一つです。

</details>

<br>

<img src="../assets/h_about.ja.png" alt="翻訳について" height="48">

11 言語すべてを **Claude Opus 4.8**（Anthropic）が翻訳 — インターフェースからシーンまで完全翻訳。

翻訳は一行ずつではありません: モデルはシーン全体を見るため、セリフは各キャラクターの声を保ちます。Opus 4.8 は Anthropic のフラッグシップモデルで、現在もっとも翻訳に強いモデルのひとつです。

<br>

<img src="../assets/h_fix.ja.png" alt="うまくいかないときは" height="48">

<details>
<summary>言語選択が表示されない</summary>
<br>

メインメニューで開きます。以降は左下のボタンか **L** キー。見当たらない場合は展開先が違います: アーカイブの `game/` フォルダを `SpecialHaremClass.exe` の隣のゲームフォルダに統合してください。

</details>
<details>
<summary>ゲームの文章が英語のまま</summary>
<br>

アーカイブの中身がゲームフォルダに入っているか（`game/` と `_extract/` が exe の隣）確認し、ゲームを再起動してください。

</details>
<details>
<summary>日本語や韓国語が四角に化ける</summary>
<br>

同梱フォントが `game/` に入っていません。アーカイブをゲームフォルダの中へ展開し直してください。

</details>
<details>
<summary>ゲーム更新後に翻訳が消えた</summary>
<br>

翻訳は v0.4.6-part2c 向けです。ゲーム更新後にインストーラを再実行してください。新規の行は MOD が更新されるまで英語のままです。

</details>

<br>

<img src="../assets/h_translators.ja.png" alt="翻訳者の方へ" height="48">

翻訳データは [`mod/_extract/strings/`](../../mod/_extract/strings) のただの JSON です: キーが英語原文、値が訳文。編集後にゲームを再起動すれば反映されます。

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
