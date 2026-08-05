<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
[<kbd> Українська </kbd>](README.uk.md)
[<kbd> Deutsch </kbd>](README.de.md)
[<kbd> Español </kbd>](README.es.md)
[<kbd> Français </kbd>](README.fr.md)
<kbd> ● Polski </kbd>
[<kbd> Português </kbd>](README.pt.md)
[<kbd> Türkçe </kbd>](README.tr.md)
[<kbd> 中文 </kbd>](README.zh.md)
[<kbd> 日本語 </kbd>](README.ja.md)
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

Mod tłumaczy **Special Harem Class** na 11 języków. Język ustawia instalator
z archiwum — `INSTALL_POLISH.bat` i analogiczne dla pozostałych; oryginał w każdej chwili
przywraca `INSTALL_ENGLISH.bat`. Sama gra nie wchodzi w skład archiwum.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.pl.png" width="420" alt="Pobierz najnowsze wydanie"></a>

<img src="../assets/shot.png" alt="zrzut z gry" width="920">

</div>

<img src="../assets/h_install.pl.png" alt="Instalacja" height="48">

1. Pobierz `SpecialHaremClass-i18n-v0.1.0.zip` ze [strony wydań](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Rozpakuj archiwum do folderu gry — tam, gdzie leży `SpecialHaremClass.exe`.
3. Uruchom instalator swojego języka — np. `INSTALL_POLISH.bat` — poczekaj na `Done` i całkowicie zrestartuj grę.

Wymaga [Pythona 3](https://www.python.org/downloads/) — przy instalacji zaznacz „Add python.exe to PATH”. Zbudowane pod **Special Harem Class v0.4.6-part2c**.

Powinno wyglądać tak:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← gra
├─ INSTALL_POLISH.bat         ┐
├─ INSTALL_LANGUAGE.bat       │  z archiwum
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Zmiana języka lub powrót do angielskiego</summary>
<br>

Uruchom inny `INSTALL_*.bat` — język można zmieniać dowolną liczbę razy. `INSTALL_ENGLISH.bat` przywraca oryginał, `INSTALL_LANGUAGE.bat` otwiera menu ze wszystkimi dostępnymi językami.

</details>

<br>

<img src="../assets/h_about.pl.png" alt="O tłumaczeniu" height="48">

Wszystkie 11 języków przetłumaczył model **Claude Opus 4.8** (Anthropic) — w całości, od interfejsu po sceny.

Tłumaczenie nie powstawało linia po linii: model widzi całą scenę, więc kwestie zachowują charakter postaci. Opus 4.8 to flagowy model Anthropic i jeden z najmocniejszych w tłumaczeniach obecnie.

<br>

<img src="../assets/h_fix.pl.png" alt="Gdy coś pójdzie nie tak" height="48">

<details>
<summary>Instalator pisze FAILED albo okno od razu się zamyka</summary>
<br>

Nie znaleziono Pythona. Zainstaluj [Pythona 3](https://www.python.org/downloads/), zaznacz „Add python.exe to PATH” i uruchom instalator ponownie.

</details>
<details>
<summary>Tekst w grze wciąż jest po angielsku</summary>
<br>

Gra była otwarta podczas instalacji. Zamknij ją całkowicie, uruchom instalator jeszcze raz i dopiero potem grę.

</details>
<details>
<summary>Kwadraty zamiast japońskiego lub koreańskiego</summary>
<br>

Archiwum rozpakowano do złego folderu. Sprawdź, czy `_tools/` i `game/` leżą obok `SpecialHaremClass.exe`, i uruchom instalator ponownie.

</details>
<details>
<summary>Gra się zaktualizowała i tłumaczenie zniknęło</summary>
<br>

Tłumaczenie celuje w v0.4.6-part2c. Po aktualizacji gry uruchom swój instalator ponownie; nowe linie pozostaną angielskie do czasu aktualizacji moda.

</details>

<br>

<img src="../assets/h_translators.pl.png" alt="Dla tłumaczy" height="48">

Teksty tłumaczenia to zwykłe JSON-y w [`mod/_extract/strings/`](../../mod/_extract/strings): klucz to angielska linia, wartość — tłumaczenie. Po poprawce uruchom swój `INSTALL_*.bat` ponownie, a zmiana trafi do gry.

Pull requesty mile widziane.

<img src="../assets/h_game.pl.png" alt="Gra" height="48">

**Special Harem Class** tworzy **kagetodev** — mod zawiera wyłącznie tłumaczenie, sama gra nie wchodzi w jego skład.

Jeśli tłumaczenie ci się przydało, wesprzyj twórcę: kup grę i zostaw recenzję.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.pl.png" alt="Zostaw gwiazdkę" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Dołączone fonty — Noto Sans JP/KR (SIL OFL).

Nie mam związku z autorem gry.

</div>
