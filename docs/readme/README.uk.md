<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
<kbd> ● Українська </kbd>
[<kbd> Deutsch </kbd>](README.de.md)
[<kbd> Español </kbd>](README.es.md)
[<kbd> Français </kbd>](README.fr.md)
[<kbd> Polski </kbd>](README.pl.md)
[<kbd> Português </kbd>](README.pt.md)
[<kbd> Türkçe </kbd>](README.tr.md)
[<kbd> 中文 </kbd>](README.zh.md)
[<kbd> 日本語 </kbd>](README.ja.md)
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.2.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

Мод перекладає **Special Harem Class** 11 мовами. Мова обирається просто у грі —
на окремому екрані з плитками прапорів; застосовується миттєво, змінювати можна будь-коли.
Сама гра до архіву не входить.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.uk.png" width="420" alt="Завантажити останній реліз"></a>
<a href="https://discord.gg/FXsWMq9Rv7"><img src="../assets/btn_discord.uk.png" width="596" alt="Наш Discord-сервер"></a>

## 💰 Підтримати переклади · Замовити переклад будь-якої гри

Сподобався переклад? Підтримайте проєкт донатом у криптовалюті. Також можна **замовити переклад будь-якої гри** за донат **від $20**.

📧 Замовлення та зв'язок: [novokex@gmail.com](mailto:novokex@gmail.com)

| Монета | Мережа | Адреса |
| :---: | :---: | :--- |
| **USDT** | TON | `UQDweoL-JmiDeyVCxIybr9NsH-4Ojnw9zplipMRLZGafX3jd` |
| **USDT** | TRON (TRC-20) | `TKWAByL6koBMLt6XZoasqVc2zxEtiCGxWL` |
| **USDT** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDT** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |
| **USDC** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDC** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |

<img src="../assets/shot.png" alt="скриншот гри" width="920">

</div>

<img src="../assets/h_install.uk.png" alt="Встановлення" height="48">

1. Завантажте `SpecialHaremClass-i18n-v0.2.0.zip` зі [сторінки релізів](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Розпакуйте архів у теку гри — туди, де лежить `SpecialHaremClass.exe`.
3. Запустіть гру — на головному меню сам відкриється вибір мови. Оберіть плитку, підтвердіть — застосується одразу.

Нічого додатково встановлювати не потрібно. Зібрано під **Special Harem Class v0.4.6-part2c**.

Має вийти так:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← гра
├─ game/                      ┐
├─ _extract/                  │  з архіву
└─ README.txt                 ┘
```

<details>
<summary>Змінити мову пізніше</summary>
<br>

Кнопка з поточною мовою в головному меню (ліворуч унизу) або клавіша **L** відкривають той самий екран. Перемикання миттєве; англійська — така сама плитка.

</details>

<br>

<img src="../assets/h_about.uk.png" alt="Про переклад" height="48">

Усі 11 мов перекладені моделлю **Claude Opus 4.8** (Anthropic) — повністю, від інтерфейсу до сцен.

Переклад робився не порядково: модель бачить сцену цілком, тому репліки зберігають характер персонажів. Opus 4.8 — флагманська модель Anthropic, одна з найсильніших у перекладі на сьогодні.

<br>

<img src="../assets/h_fix.uk.png" alt="Якщо щось пішло не так" height="48">

<details>
<summary>Вибір мови не з'явився</summary>
<br>

Він відкривається на головному меню; пізніше — кнопка ліворуч унизу або клавіша **L**. Якщо їх немає, архів розпаковано не туди: тека `game/` з архіву має злитися з текою гри поруч із `SpecialHaremClass.exe`.

</details>
<details>
<summary>Текст у грі залишився англійським</summary>
<br>

Перевірте, що вміст архіву ліг у теку гри (`game/` і `_extract/` поруч з exe), і перезапустіть гру.

</details>
<details>
<summary>Квадрати замість японської чи корейської</summary>
<br>

Шрифти з архіву не потрапили в `game/`. Розпакуйте архів заново — у теку гри, а не поруч із нею.

</details>
<details>
<summary>Гра оновилася, і переклад злетів</summary>
<br>

Переклад зібрано під v0.4.6-part2c. Після оновлення гри запустіть свій батник заново; нові рядки залишаться англійськими, доки не вийде оновлення мода.

</details>

<br>

<img src="../assets/h_translators.uk.png" alt="Перекладачам" height="48">

Рядки перекладу — звичайні JSON у [`mod/_extract/strings/`](../../mod/_extract/strings): ключ — англійський рядок, значення — переклад. Виправили — перезапустіть гру, і правка підхопиться.

Пул-реквести вітаються.

<img src="../assets/h_game.uk.png" alt="Гра" height="48">

**Special Harem Class** робить **kagetodev** — мод містить лише переклад, сама гра до нього не входить.

Якщо переклад став вам у пригоді, підтримайте розробника: купіть гру та залиште відгук.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.uk.png" alt="Постав зірку" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Шрифти в комплекті — Noto Sans JP/KR (SIL OFL).

До автора гри стосунку не маю.

</div>
