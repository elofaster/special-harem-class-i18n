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
<kbd> ● Türkçe </kbd>
[<kbd> 中文 </kbd>](README.zh.md)
[<kbd> 日本語 </kbd>](README.ja.md)
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.2.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

Mod, **Special Harem Class** oyununu 11 dile çevirir. Dil doğrudan oyunun içinde seçilir —
bayrak kutucuklu ayrı bir ekranda; anında uygulanır, istediğiniz an değiştirilir.
Oyunun kendisi arşive dahil değildir.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.tr.png" width="420" alt="Son sürümü indir"></a>
<a href="https://discord.gg/FXsWMq9Rv7"><img src="../assets/btn_discord.tr.png" width="497" alt="Discord'a katıl"></a>

## 💰 Çevirilere destek ol · Herhangi bir oyunun çevirisini sipariş et

Bu çeviriyi beğendiysen projeyi kripto bağışıyla destekleyebilirsin. Ayrıca **20 $ ve üzeri** bir bağışla **herhangi bir oyunun çevirisini** sipariş edebilirsin.

📧 Sipariş ve iletişim: [novokex@gmail.com](mailto:novokex@gmail.com)

| Coin | Ağ | Adres |
| :---: | :---: | :--- |
| **USDT** | TON | `UQDweoL-JmiDeyVCxIybr9NsH-4Ojnw9zplipMRLZGafX3jd` |
| **USDT** | TRON (TRC-20) | `TKWAByL6koBMLt6XZoasqVc2zxEtiCGxWL` |
| **USDT** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDT** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |
| **USDC** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDC** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |

<img src="../assets/shot.png" alt="oyun ekran görüntüsü" width="920">

</div>

<img src="../assets/h_install.tr.png" alt="Kurulum" height="48">

1. [Sürümler sayfasından](https://github.com/elofaster/special-harem-class-i18n/releases/latest) `SpecialHaremClass-i18n-v0.2.0.zip` dosyasını indirin.
2. Arşivi oyun klasörüne çıkartın — `SpecialHaremClass.exe` neredeyse oraya.
3. Oyunu başlatın — dil seçimi ana menüde kendiliğinden açılır. Bir kutucuk seçin, onaylayın — anında uygulanır.

Başka bir şey kurmanız gerekmez. **Special Harem Class v0.4.6-part2c** için derlendi.

Şöyle görünmeli:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← oyun
├─ game/                      ┐
├─ _extract/                  │  arşivden
└─ README.txt                 ┘
```

<details>
<summary>Dili sonradan değiştirmek</summary>
<br>

Ana menüdeki mevcut dil düğmesi (sol altta) veya **L** tuşu aynı ekranı açar. Geçiş anlıktır; İngilizce de sıradan bir kutucuktur.

</details>

<br>

<img src="../assets/h_about.tr.png" alt="Çeviri hakkında" height="48">

11 dilin tamamı **Claude Opus 4.8** (Anthropic) tarafından çevrildi — eksiksiz, arayüzden sahnelere kadar.

Çeviri satır satır yapılmadı: model sahnenin tamamını görür, bu yüzden replikler her karakterin sesini korur. Opus 4.8, Anthropic'in amiral gemisi modeli ve bugün çevirideki en güçlülerden biri.

<br>

<img src="../assets/h_fix.tr.png" alt="Bir şeyler ters giderse" height="48">

<details>
<summary>Dil seçimi görünmüyor</summary>
<br>

Ana menüde açılır; sonrasında sol alttaki düğme veya **L** tuşu. Yoksa arşiv yanlış yere çıkarılmış demektir: arşivdeki `game/` klasörü, `SpecialHaremClass.exe` yanındaki oyun klasörüyle birleşmelidir.

</details>
<details>
<summary>Oyun metni hâlâ İngilizce</summary>
<br>

Arşiv içeriğinin oyun klasörüne (`game/` ve `_extract/` exe'nin yanında) çıktığından emin olun ve oyunu yeniden başlatın.

</details>
<details>
<summary>Japonca veya Korece yerine kareler</summary>
<br>

Paketteki yazı tipleri `game/` içine gitmemiş. Arşivi yeniden çıkartın — oyun klasörünün içine, yanına değil.

</details>
<details>
<summary>Oyun güncellendi ve çeviri bozuldu</summary>
<br>

Çeviri v0.4.6-part2c içindir. Oyun güncellendikten sonra kurucunuzu yeniden çalıştırın; yeni satırlar mod güncellenene kadar İngilizce kalır.

</details>

<br>

<img src="../assets/h_translators.tr.png" alt="Çevirmenler için" height="48">

Çeviri metinleri [`mod/_extract/strings/`](../../mod/_extract/strings) içindeki düz JSON dosyalarıdır: anahtar İngilizce satır, değer çeviridir. Düzenledikten sonra oyunu yeniden başlatın — düzeltme uygulanır.

Pull request'ler memnuniyetle karşılanır.

<img src="../assets/h_game.tr.png" alt="Oyun" height="48">

**Special Harem Class**, **kagetodev** yapımıdır — mod yalnızca çeviriyi içerir, oyunun kendisi dahil değildir.

Çeviri işinize yaradıysa geliştiriciyi destekleyin: oyunu satın alın ve bir yorum bırakın.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.tr.png" alt="Yıldız bırak" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Paketteki yazı tipleri — Noto Sans JP/KR (SIL OFL).

Oyunun yapımcısıyla bir bağım yok.

</div>
