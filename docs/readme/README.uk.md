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

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

Мод перекладає **Special Harem Class** 11 мовами. Мова ставиться установником
з архіву — `INSTALL_UKRAINIAN.bat` і такі самі для інших; оригінал будь-якої миті
повертає `INSTALL_ENGLISH.bat`. Сама гра до архіву не входить.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.uk.png" width="420" alt="Завантажити останній реліз"></a>

<img src="../assets/shot.png" alt="скриншот гри" width="920">

</div>

<img src="../assets/h_install.uk.png" alt="Встановлення" height="48">

1. Завантажте `SpecialHaremClass-i18n-v0.1.0.zip` зі [сторінки релізів](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Розпакуйте архів у теку гри — туди, де лежить `SpecialHaremClass.exe`.
3. Запустіть батник своєї мови — наприклад `INSTALL_UKRAINIAN.bat`, — дочекайтеся `Done` і повністю перезапустіть гру.

Потрібен установлений [Python 3](https://www.python.org/downloads/) — під час інсталяції позначте «Add python.exe to PATH». Зібрано під **Special Harem Class v0.4.6-part2c**.

Має вийти так:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← гра
├─ INSTALL_UKRAINIAN.bat      ┐
├─ INSTALL_LANGUAGE.bat       │  з архіву
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Змінити мову або повернути англійську</summary>
<br>

Запустіть інший `INSTALL_*.bat` — мову можна міняти скільки завгодно разів. `INSTALL_ENGLISH.bat` повертає оригінал, `INSTALL_LANGUAGE.bat` відкриває меню з усіма доступними мовами.

</details>

<br>

<img src="../assets/h_about.uk.png" alt="Про переклад" height="48">

Усі 11 мов перекладені моделлю **Claude Opus 4.8** (Anthropic) — повністю, від інтерфейсу до сцен.

Переклад робився не порядково: модель бачить сцену цілком, тому репліки зберігають характер персонажів. Opus 4.8 — флагманська модель Anthropic, одна з найсильніших у перекладі на сьогодні.

<br>

<img src="../assets/h_fix.uk.png" alt="Якщо щось пішло не так" height="48">

<details>
<summary>Батник пише FAILED або вікно одразу закривається</summary>
<br>

Не знайдено Python. Установіть [Python 3](https://www.python.org/downloads/), позначте «Add python.exe to PATH» і запустіть батник ще раз.

</details>
<details>
<summary>Текст у грі залишився англійським</summary>
<br>

Гра була відкрита під час установлення. Повністю закрийте її, запустіть батник заново і лише потім гру.

</details>
<details>
<summary>Квадрати замість японської чи корейської</summary>
<br>

Архів розпаковано не в теку гри. Перевірте, що `_tools/` і `game/` лягли поруч із `SpecialHaremClass.exe`, і запустіть батник знову.

</details>
<details>
<summary>Гра оновилася, і переклад злетів</summary>
<br>

Переклад зібрано під v0.4.6-part2c. Після оновлення гри запустіть свій батник заново; нові рядки залишаться англійськими, доки не вийде оновлення мода.

</details>

<br>

<img src="../assets/h_translators.uk.png" alt="Перекладачам" height="48">

Рядки перекладу — звичайні JSON у [`mod/_extract/strings/`](../../mod/_extract/strings): ключ — англійський рядок, значення — переклад. Виправили — запустіть свій `INSTALL_*.bat` заново, і правка опиниться у грі.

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
