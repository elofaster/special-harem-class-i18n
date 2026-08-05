<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
[<kbd> Українська </kbd>](README.uk.md)
[<kbd> Deutsch </kbd>](README.de.md)
<kbd> ● Español </kbd>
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

El mod traduce **Special Harem Class** a 11 idiomas. El idioma se aplica con un instalador
del archivo — `INSTALL_SPANISH.bat` y análogos para el resto; el original vuelve en cualquier
momento con `INSTALL_ENGLISH.bat`. El juego no va incluido.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.es.png" width="420" alt="Descargar la última versión"></a>

<img src="../assets/shot.png" alt="captura del juego" width="920">

</div>

<img src="../assets/h_install.es.png" alt="Instalación" height="48">

1. Descarga `SpecialHaremClass-i18n-v0.1.0.zip` desde la [página de releases](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Extrae el archivo en la carpeta del juego, donde está `SpecialHaremClass.exe`.
3. Ejecuta el instalador de tu idioma — por ejemplo `INSTALL_SPANISH.bat` —, espera el `Done` y reinicia el juego por completo.

Requiere [Python 3](https://www.python.org/downloads/) — marca “Add python.exe to PATH” durante la instalación. Compilado para **Special Harem Class v0.4.6-part2c**.

Debería quedar así:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← el juego
├─ INSTALL_SPANISH.bat        ┐
├─ INSTALL_LANGUAGE.bat       │  del archivo
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Cambiar de idioma o volver al inglés</summary>
<br>

Ejecuta otro `INSTALL_*.bat` — puedes cambiar cuantas veces quieras. `INSTALL_ENGLISH.bat` restaura el original y `INSTALL_LANGUAGE.bat` abre un menú con todos los idiomas disponibles.

</details>

<br>

<img src="../assets/h_about.es.png" alt="Sobre la traducción" height="48">

Los 11 idiomas fueron traducidos por **Claude Opus 4.8** (Anthropic) — íntegramente, de la interfaz a las escenas.

La traducción no se hizo línea a línea: el modelo ve la escena completa, así que los diálogos conservan la voz de cada personaje. Opus 4.8 es el modelo insignia de Anthropic y uno de los más fuertes en traducción hoy.

<br>

<img src="../assets/h_fix.es.png" alt="Si algo sale mal" height="48">

<details>
<summary>El instalador dice FAILED o se cierra al instante</summary>
<br>

No se encontró Python. Instala [Python 3](https://www.python.org/downloads/), marca “Add python.exe to PATH” y ejecuta el instalador de nuevo.

</details>
<details>
<summary>El texto del juego sigue en inglés</summary>
<br>

El juego estaba abierto durante la instalación. Ciérralo por completo, ejecuta el instalador otra vez y solo entonces abre el juego.

</details>
<details>
<summary>Cuadrados en vez de japonés o coreano</summary>
<br>

El archivo se extrajo en la carpeta equivocada. Comprueba que `_tools/` y `game/` estén junto a `SpecialHaremClass.exe` y ejecuta el instalador de nuevo.

</details>
<details>
<summary>El juego se actualizó y la traducción se rompió</summary>
<br>

La traducción apunta a v0.4.6-part2c. Tras una actualización del juego, ejecuta tu instalador otra vez; las líneas nuevas seguirán en inglés hasta que se actualice el mod.

</details>

<br>

<img src="../assets/h_translators.es.png" alt="Para traductores" height="48">

Las cadenas de traducción son JSON planos en [`mod/_extract/strings/`](../../mod/_extract/strings): la clave es la línea en inglés y el valor, la traducción. Tras editar, ejecuta tu `INSTALL_*.bat` de nuevo y el arreglo llega al juego.

Los pull requests son bienvenidos.

<img src="../assets/h_game.es.png" alt="El juego" height="48">

**Special Harem Class** es obra de **kagetodev** — el mod contiene solo la traducción; el juego no va incluido.

Si la traducción te sirvió, apoya al desarrollador: compra el juego y deja una reseña.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.es.png" alt="Deja una estrella" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Fuentes incluidas — Noto Sans JP/KR (SIL OFL).

Sin relación con el autor del juego.

</div>
