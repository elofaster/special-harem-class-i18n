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
[<kbd> 日本語 </kbd>](README.ja.md)
<kbd> ● 한국어 </kbd>

<br>

[![Release](https://img.shields.io/badge/RELEASE-v0.1.0-cb2c4e?style=for-the-badge&labelColor=14281c)](https://github.com/elofaster/special-harem-class-i18n/releases/latest)
![Game](https://img.shields.io/badge/SPECIAL%20HAREM%20CLASS-v0.4.6--part2c-2e6b46?style=for-the-badge&labelColor=14281c)
[![Engine](https://img.shields.io/badge/ENGINE-REN%27PY-8a8f98?style=for-the-badge&labelColor=14281c)](https://www.renpy.org)

이 모드는 **Special Harem Class** 를 11개 언어로 번역합니다. 언어는 압축 파일의 설치기로 적용 —
한국어는 `INSTALL_KOREAN.bat`. `INSTALL_ENGLISH.bat` 로 언제든 원문으로 되돌릴 수 있습니다. 게임 본체는 포함되지 않습니다.

<a href="https://github.com/elofaster/special-harem-class-i18n/releases/latest"><img src="../assets/btn_download.ko.png" width="420" alt="최신 릴리스 다운로드"></a>

<img src="../assets/shot.png" alt="게임 스크린샷" width="920">

</div>

<img src="../assets/h_install.ko.png" alt="설치" height="48">

1. [릴리스 페이지](https://github.com/elofaster/special-harem-class-i18n/releases/latest)에서 `SpecialHaremClass-i18n-v0.1.0.zip` 을 받습니다.
2. 압축을 게임 폴더에, `SpecialHaremClass.exe` 가 있는 곳에 풉니다.
3. 자기 언어의 설치기를 실행합니다 — 예: `INSTALL_KOREAN.bat`. `Done` 이 뜨면 게임을 완전히 재시작하세요.

[Python 3](https://www.python.org/downloads/) 이 필요합니다 — 설치 시 “Add python.exe to PATH” 를 체크하세요. 대상: **Special Harem Class v0.4.6-part2c**.

이렇게 되어 있으면 됩니다:

```text
SpecialHaremClass/
├─ SpecialHaremClass.exe      ← 게임 본체
├─ INSTALL_KOREAN.bat         ┐
├─ INSTALL_LANGUAGE.bat       │  압축 파일에서
├─ _tools/   _extract/        │
└─ game/                      ┘
```

<details>
<summary>언어 바꾸기 · 영어로 되돌리기</summary>
<br>

다른 `INSTALL_*.bat` 을 실행하면 됩니다 — 몇 번이든 바꿀 수 있습니다. `INSTALL_ENGLISH.bat` 은 원문을 복원하고, `INSTALL_LANGUAGE.bat` 은 사용 가능한 모든 언어의 메뉴를 엽니다.

</details>

<br>

<img src="../assets/h_about.ko.png" alt="번역에 대하여" height="48">

11개 언어 전부를 **Claude Opus 4.8** (Anthropic) 이 번역했습니다 — 인터페이스부터 장면까지 전체 번역.

번역은 한 줄씩 하지 않았습니다: 모델이 장면 전체를 보기 때문에 대사가 각 캐릭터의 목소리를 유지합니다. Opus 4.8 은 Anthropic 의 플래그십 모델이며 현재 번역에서 가장 강력한 모델 중 하나입니다.

<br>

<img src="../assets/h_fix.ko.png" alt="문제가 생겼다면" height="48">

<details>
<summary>설치기가 FAILED 라고 하거나 창이 바로 닫혀요</summary>
<br>

Python 을 찾지 못했습니다. [Python 3](https://www.python.org/downloads/) 을 설치하고 “Add python.exe to PATH” 를 체크한 뒤 설치기를 다시 실행하세요.

</details>
<details>
<summary>게임 텍스트가 여전히 영어예요</summary>
<br>

설치 중에 게임이 켜져 있었습니다. 게임을 완전히 종료하고 설치기를 다시 실행한 다음 게임을 켜세요.

</details>
<details>
<summary>일본어·한국어가 네모로 나와요</summary>
<br>

압축을 엉뚱한 폴더에 풀었습니다. `_tools/` 와 `game/` 가 `SpecialHaremClass.exe` 옆에 있는지 확인하고 설치기를 다시 실행하세요.

</details>
<details>
<summary>게임이 업데이트되자 번역이 사라졌어요</summary>
<br>

번역은 v0.4.6-part2c 대상입니다. 게임 업데이트 후 설치기를 다시 실행하세요; 새 줄은 모드가 업데이트될 때까지 영어로 남습니다.

</details>

<br>

<img src="../assets/h_translators.ko.png" alt="번역자를 위해" height="48">

번역 문자열은 [`mod/_extract/strings/`](../../mod/_extract/strings) 의 순수 JSON 입니다: 키는 영어 원문, 값은 번역. 수정 후 자기 `INSTALL_*.bat` 을 다시 실행하면 게임에 반영됩니다.

Pull Request 환영합니다.

<img src="../assets/h_game.ko.png" alt="게임" height="48">

**Special Harem Class** 는 **kagetodev** 가 만듭니다 — 이 모드에는 번역만 들어 있고 게임 본체는 포함되지 않습니다.

번역이 도움이 됐다면 개발자를 응원해 주세요: 게임을 구매하고 리뷰를 남겨 주세요.

[itch.io](https://kagetodev.itch.io/special-harem-class)

<div align="center">

<img src="../assets/divider.png" width="560">

<a href="https://github.com/elofaster/special-harem-class-i18n"><img src="../assets/star.ko.png" alt="별 남기기" width="720"></a>

<a href="https://github.com/elofaster"><img src="../assets/sign.png" alt="elofaster" height="66"></a>

동봉 폰트 — Noto Sans JP/KR (SIL OFL).

게임 제작자와는 무관합니다.

</div>
