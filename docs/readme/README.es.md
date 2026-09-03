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

[![Release](https://img.shields.io/badge/RELEASE-v0.2.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

El mod traduce **Special Harem Class** a 11 idiomas. El idioma se elige directamente en el
juego — en una pantalla propia con mosaicos de banderas; se aplica al instante y se puede
cambiar cuando quieras. El juego no va incluido.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.es.png" width="420" alt="Descargar la última versión"></a>
<a href="https://discord.gg/FXsWMq9Rv7"><img src="../assets/btn_discord.es.png" width="529" alt="Únete al Discord"></a>

## 💰 Apoya las traducciones · Encarga la traducción de cualquier juego

¿Te gusta esta traducción? Apoya el proyecto con una donación en criptomonedas. También puedes **encargar la traducción de cualquier juego** por una donación **desde 20 $**.

📧 Encargos y contacto: [novokex@gmail.com](mailto:novokex@gmail.com)

| Moneda | Red | Dirección |
| :---: | :---: | :--- |
| **USDT** | TON | `UQDweoL-JmiDeyVCxIybr9NsH-4Ojnw9zplipMRLZGafX3jd` |
| **USDT** | TRON (TRC-20) | `TKWAByL6koBMLt6XZoasqVc2zxEtiCGxWL` |
| **USDT** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDT** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |
| **USDC** | Ethereum (ERC-20) | `0x4718619DA946Aa243bedF9D22b90930f034567b3` |
| **USDC** | Solana | `HnzTfY39D2a1jbfS2mD1NV3SnaypW54KiGa54xbCGdJx` |

<img src="../assets/shot.png" alt="captura del juego" width="920">

</div>

<img src="../assets/h_install.es.png" alt="Instalación" height="48">

1. Descarga `SpecialHaremClass-i18n-v0.2.0.zip` desde la [página de releases](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Extrae el archivo en la carpeta del juego, donde está `SpecialHaremClass.exe`.
3. Inicia el juego — el selector de idioma se abre solo en el menú principal. Elige un mosaico, confirma — se aplica al instante.

No hace falta instalar nada más. Compilado para **Special Harem Class v0.4.6-part2c**.

Debería quedar así:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← el juego
├─ game/                      ┐
├─ _extract/                  │  del archivo
└─ README.txt                 ┘
```

<details>
<summary>Cambiar de idioma más tarde</summary>
<br>

El botón con el idioma actual en el menú principal (abajo a la izquierda) o la tecla **L** abren la misma pantalla. El cambio es instantáneo; el inglés es un mosaico más.

</details>

<br>

<img src="../assets/h_about.es.png" alt="Sobre la traducción" height="48">

Los 11 idiomas fueron traducidos por **Claude Opus 4.8** (Anthropic) — íntegramente, de la interfaz a las escenas.

La traducción no se hizo línea a línea: el modelo ve la escena completa, así que los diálogos conservan la voz de cada personaje. Opus 4.8 es el modelo insignia de Anthropic y uno de los más fuertes en traducción hoy.

<br>

<img src="../assets/h_fix.es.png" alt="Si algo sale mal" height="48">

<details>
<summary>El selector de idioma no aparece</summary>
<br>

Se abre en el menú principal; después usa el botón de abajo a la izquierda o la tecla **L**. Si no están, el archivo se extrajo mal: la carpeta `game/` del archivo debe fusionarse con la carpeta del juego junto a `SpecialHaremClass.exe`.

</details>
<details>
<summary>El texto del juego sigue en inglés</summary>
<br>

Comprueba que el contenido del archivo quedó en la carpeta del juego (`game/` y `_extract/` junto al exe) y reinicia el juego.

</details>
<details>
<summary>Cuadrados en vez de japonés o coreano</summary>
<br>

Las fuentes incluidas no llegaron a `game/`. Vuelve a extraer el archivo — dentro de la carpeta del juego, no al lado.

</details>
<details>
<summary>El juego se actualizó y la traducción se rompió</summary>
<br>

La traducción apunta a v0.4.6-part2c. Tras una actualización del juego, ejecuta tu instalador otra vez; las líneas nuevas seguirán en inglés hasta que se actualice el mod.

</details>

<br>

<img src="../assets/h_translators.es.png" alt="Para traductores" height="48">

Las cadenas de traducción son JSON planos en [`mod/_extract/strings/`](../../mod/_extract/strings): la clave es la línea en inglés y el valor, la traducción. Tras editar, reinicia el juego y el arreglo se aplica.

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
