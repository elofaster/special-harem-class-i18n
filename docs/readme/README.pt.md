<div align="center">

<img src="../assets/banner.png" alt="Special Harem Class — i18n" width="920">

[<kbd> English </kbd>](../../README.md)
[<kbd> Русский </kbd>](README.ru.md)
[<kbd> Українська </kbd>](README.uk.md)
[<kbd> Deutsch </kbd>](README.de.md)
[<kbd> Español </kbd>](README.es.md)
[<kbd> Français </kbd>](README.fr.md)
[<kbd> Polski </kbd>](README.pl.md)
<kbd> ● Português </kbd>
[<kbd> Türkçe </kbd>](README.tr.md)
[<kbd> 中文 </kbd>](README.zh.md)
[<kbd> 日本語 </kbd>](README.ja.md)
[<kbd> 한국어 </kbd>](README.ko.md)

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

O mod traduz **Special Harem Class** para 11 idiomas. O idioma é aplicado por um instalador
do arquivo — `INSTALL_PORTUGUESE.bat` e equivalentes para os demais; o original volta a qualquer
momento com `INSTALL_ENGLISH.bat`. O jogo em si não está incluído.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.pt.png" width="420" alt="Baixar a versão mais recente"></a>

<img src="../assets/shot.png" alt="captura do jogo" width="920">

</div>

<img src="../assets/h_install.pt.png" alt="Instalação" height="48">

1. Baixe `SpecialHaremClass-i18n-v0.1.0.zip` na [página de releases](https://github.com/elofaster/special-harem-class-i18n/releases/latest).
2. Extraia o arquivo para a pasta do jogo — onde está `SpecialHaremClass.exe`.
3. Execute o instalador do seu idioma — por exemplo `INSTALL_PORTUGUESE.bat` —, aguarde o `Done` e reinicie o jogo por completo.

Requer [Python 3](https://www.python.org/downloads/) — marque “Add python.exe to PATH” durante a instalação. Feito para **Special Harem Class v0.4.6-part2c**.

Deve ficar assim:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← o jogo
├─ INSTALL_PORTUGUESE.bat     ┐
├─ INSTALL_LANGUAGE.bat       │  do arquivo
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>Trocar de idioma ou voltar ao inglês</summary>
<br>

Execute outro `INSTALL_*.bat` — dá para trocar quantas vezes quiser. `INSTALL_ENGLISH.bat` restaura o original e `INSTALL_LANGUAGE.bat` abre um menu com todos os idiomas disponíveis.

</details>

<br>

<img src="../assets/h_about.pt.png" alt="Sobre a tradução" height="48">

Os 11 idiomas foram traduzidos pelo **Claude Opus 4.8** (Anthropic) — na íntegra, da interface às cenas.

A tradução não foi feita linha a linha: o modelo vê a cena inteira, então as falas mantêm a voz de cada personagem. O Opus 4.8 é o modelo principal da Anthropic e um dos mais fortes em tradução hoje.

<br>

<img src="../assets/h_fix.pt.png" alt="Se algo der errado" height="48">

<details>
<summary>O instalador diz FAILED ou fecha na hora</summary>
<br>

Python não foi encontrado. Instale o [Python 3](https://www.python.org/downloads/), marque “Add python.exe to PATH” e rode o instalador de novo.

</details>
<details>
<summary>O texto do jogo continua em inglês</summary>
<br>

O jogo estava aberto durante a instalação. Feche-o por completo, rode o instalador novamente e só então abra o jogo.

</details>
<details>
<summary>Quadrados no lugar de japonês ou coreano</summary>
<br>

O arquivo foi extraído na pasta errada. Confira se `_tools/` e `game/` estão ao lado de `SpecialHaremClass.exe` e rode o instalador de novo.

</details>
<details>
<summary>O jogo atualizou e a tradução quebrou</summary>
<br>

A tradução mira a v0.4.6-part2c. Depois de uma atualização do jogo, rode seu instalador de novo; linhas novas ficam em inglês até o mod ser atualizado.

</details>

<br>

<img src="../assets/h_translators.pt.png" alt="Para tradutores" height="48">

As strings de tradução são JSON simples em [`mod/_extract/strings/`](../../mod/_extract/strings): a chave é a linha em inglês, o valor é a tradução. Depois de editar, rode seu `INSTALL_*.bat` de novo e o ajuste chega ao jogo.

Pull requests são bem-vindos.

<img src="../assets/h_game.pt.png" alt="O jogo" height="48">

**Special Harem Class** é feito por **kagetodev** — o mod contém apenas a tradução; o jogo em si não está incluído.

Se a tradução foi útil para você, apoie o desenvolvedor: compre o jogo e deixe uma avaliação.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.pt.png" alt="Deixe uma estrela" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

Fontes incluídas — Noto Sans JP/KR (SIL OFL).

Sem relação com o autor do jogo.

</div>
