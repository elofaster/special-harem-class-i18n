# -*- coding: utf-8 -*-
"""
Special Harem Class — install preferred language (baked scripts).

Runtime Language() multilang is unreliable for this game (menu actions etc.).
This installer bakes the chosen language into game/*.rpy like the working RU build.

Usage:
  python _tools/install_preferred_language.py
  python _tools/install_preferred_language.py --lang ru
  python _tools/install_preferred_language.py --lang en
  python _tools/install_preferred_language.py --lang ru --no-prompt
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTRACT = ROOT / "_extract" / "scripts"
GAME = ROOT / "game"
STR = ROOT / "_extract" / "strings"
WORK = STR / "work"
TL_RU = GAME / "tl" / "russian"
TL_ES = GAME / "tl" / "spanish"
TL_UK = GAME / "tl" / "ukrainian"
TL_FR = GAME / "tl" / "french"
TL_DE = GAME / "tl" / "german"
ES_WORK = STR / "work_es"
UK_WORK = STR / "work_uk"
FR_WORK = STR / "work_fr"
DE_WORK = STR / "work_de"
TL_PL = GAME / "tl" / "polish"
PL_WORK = STR / "work_pl"
TL_ZH = GAME / "tl" / "chinese"
ZH_WORK = STR / "work_zh"
TL_TR = GAME / "tl" / "turkish"
TR_WORK = STR / "work_tr"
REPORT = WORK / "INSTALL_LANGUAGE_REPORT.json"

# API calls whose string args must stay English
PROTECTED_API_CONTEXTS = (
    "Preference",
    "FieldPreference",
    "ShowMenu",
    "Show",
    "Hide",
    "ToggleScreen",
    "SetScreenVariable",
    "SetVariable",
    "SetField",
    "ToggleVariable",
    "ToggleField",
    "Function",
    "Call",
    "Jump",
    "ShowTransient",
    "Play",
    "Queue",
    "Stop",
    "SetMixer",
    "Language",
)

NEVER_TRANSLATE = {
    "display", "transitions", "video sprites", "show empty window", "text speed",
    "joystick", "skip", "skip unseen text", "skip after choices", "skip transitions",
    "video", "wait for voice", "voice sustain", "language", "auto-forward time",
    "auto-forward", "auto-forward after click", "automatic move", "wait voice",
    "voice volume", "music volume", "sound volume", "main volume", "mixer volume",
    "mixer mute", "all mute", "mute", "emphasize audio", "self voicing",
    "rollback side", "gl powersave", "gl framerate", "gl tearing", "font transform",
    "font size", "font line spacing", "system cursor", "renderer", "reset",
    "high contrast text", "audio when minimized", "audio when unfocused",
    "window", "fullscreen", "toggle", "enable", "disable", "left", "right",
    "hide", "show", "all", "seen", "after choices", "stop", "keep",
    "russian", "None", "english", "spanish",
}

STR_RE = re.compile(r'"(?:\\.|[^"\\])*"')


def renpy_escape(s: str) -> str:
    return (
        s.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "\\r")
        .replace("\t", "\\t")
    )


def unescape_dquote(lit: str) -> str:
    assert lit[0] == '"' and lit[-1] == '"'
    body = lit[1:-1]
    out = []
    i = 0
    while i < len(body):
        c = body[i]
        if c == "\\" and i + 1 < len(body):
            n = body[i + 1]
            mapping = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", '"': '"', "'": "'"}
            if n in mapping:
                out.append(mapping[n])
                i += 2
                continue
            if n == "u" and i + 5 < len(body):
                hexv = body[i + 2 : i + 6]
                try:
                    out.append(chr(int(hexv, 16)))
                    i += 6
                    continue
                except ValueError:
                    pass
            out.append(n)
            i += 2
            continue
        out.append(c)
        i += 1
    return "".join(out)


def load_en2ru() -> dict[str, str]:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((WORK / "progress.json").read_text(encoding="utf-8"))
    en2ru: dict[str, str] = {}
    missing = 0
    for row in cat:
        en = row["source"]
        ru = prog.get(row["id"], "")
        if not isinstance(ru, str) or not ru.strip():
            missing += 1
            continue
        if en not in en2ru:
            en2ru[en] = ru
    if missing:
        raise SystemExit(f"progress missing {missing} translations")
    return en2ru


def load_en2es() -> dict[str, str]:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((ES_WORK / "progress_es.json").read_text(encoding="utf-8"))
    en2es: dict[str, str] = {}
    missing = 0
    for row in cat:
        en = row["source"]
        es = prog.get(row["id"], "")
        if not isinstance(es, str) or not es.strip():
            missing += 1
            continue
        if en not in en2es:
            en2es[en] = es
    if missing:
        raise SystemExit(f"progress_es missing {missing} translations")
    return en2es


def load_en2uk() -> dict:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((UK_WORK / "progress_uk.json").read_text(encoding="utf-8"))
    en2uk: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        uk = prog.get(row["id"], "")
        if not isinstance(uk, str) or not uk.strip():
            missing += 1
            continue
        if en not in en2uk:
            en2uk[en] = uk
    if missing:
        raise SystemExit(f"progress_uk missing {missing} translations")
    return en2uk


def load_en2fr() -> dict:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((FR_WORK / "progress_fr.json").read_text(encoding="utf-8"))
    en2fr: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        uk = prog.get(row["id"], "")
        if not isinstance(uk, str) or not uk.strip():
            missing += 1
            continue
        if en not in en2fr:
            en2fr[en] = uk
    if missing:
        raise SystemExit(f"progress_fr missing {missing} translations")
    return en2fr




def load_en2de() -> dict:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((DE_WORK / "progress_de.json").read_text(encoding="utf-8"))
    en2de: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        uk = prog.get(row["id"], "")
        if not isinstance(uk, str) or not uk.strip():
            missing += 1
            continue
        if en not in en2de:
            en2de[en] = uk
    if missing:
        raise SystemExit(f"progress_de missing {missing} translations")
    return en2de




def load_en2pl() -> dict:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((PL_WORK / "progress_pl.json").read_text(encoding="utf-8"))
    en2pl: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        uk = prog.get(row["id"], "")
        if not isinstance(uk, str) or not uk.strip():
            missing += 1
            continue
        if en not in en2pl:
            en2pl[en] = uk
    if missing:
        raise SystemExit(f"progress_pl missing {missing} translations")
    return en2pl




def load_en2zh() -> dict:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((ZH_WORK / "progress_zh.json").read_text(encoding="utf-8"))
    en2zh: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        uk = prog.get(row["id"], "")
        if not isinstance(uk, str) or not uk.strip():
            missing += 1
            continue
        if en not in en2zh:
            en2zh[en] = uk
    if missing:
        raise SystemExit(f"progress_zh missing {missing} translations")
    return en2zh




def load_en2tr() -> dict:
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads((TR_WORK / "progress_tr.json").read_text(encoding="utf-8"))
    en2tr: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        uk = prog.get(row["id"], "")
        if not isinstance(uk, str) or not uk.strip():
            missing += 1
            continue
        if en not in en2tr:
            en2tr[en] = uk
    if missing:
        raise SystemExit(f"progress_tr missing {missing} translations")
    return en2tr




def protected_spans(text: str) -> list[tuple[int, int]]:
    spans = []
    for name in PROTECTED_API_CONTEXTS:
        for m in re.finditer(r"\b" + re.escape(name) + r"\s*\(", text):
            i = m.end() - 1
            depth = 0
            j = i
            while j < len(text):
                c = text[j]
                if c == "(":
                    depth += 1
                elif c == ")":
                    depth -= 1
                    if depth == 0:
                        spans.append((m.start(), j + 1))
                        break
                elif c in ("'", '"'):
                    q = c
                    j += 1
                    while j < len(text):
                        if text[j] == "\\":
                            j += 2
                            continue
                        if text[j] == q:
                            break
                        j += 1
                j += 1
    spans.sort()
    return spans


def translate_file_text(text: str, en2ru: dict[str, str], stats: Counter) -> str:
    spans = protected_spans(text)

    def in_protected(pos: int) -> bool:
        for a, b in spans:
            if a <= pos < b:
                return True
            if a > pos:
                break
        return False

    def repl(m: re.Match) -> str:
        lit = m.group(0)
        if in_protected(m.start()):
            stats["protected"] += 1
            return lit
        try:
            en = unescape_dquote(lit)
        except Exception:
            stats["parse_fail"] += 1
            return lit
        if en in NEVER_TRANSLATE:
            stats["never"] += 1
            return lit
        if en in en2ru:
            ru = en2ru[en]
            stats["replaced"] += 1
            return '"' + renpy_escape(ru) + '"'
        stats["kept"] += 1
        return lit

    return STR_RE.sub(repl, text)


def ensure_dejavu() -> None:
    src = ROOT / "renpy" / "common" / "DejaVuSans.ttf"
    if not src.exists():
        return
    for dest in [GAME / "DejaVuSans.ttf", GAME / "fonts" / "DejaVuSans.ttf"]:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)


def write_ru_bootstrap() -> None:
    TL_RU.mkdir(parents=True, exist_ok=True)
    (TL_RU / "00_language.rpy").write_text(
        """# Baked-RU install: force russian + fonts
init 1 python:
    try:
        renpy.change_language("russian")
    except Exception:
        try:
            _preferences.language = "russian"
        except Exception:
            pass

translate russian python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate russian style default:
    font "DejaVuSans.ttf"

translate russian style say_dialogue:
    font "DejaVuSans.ttf"

translate russian style say_label:
    font "DejaVuSans.ttf"

translate russian style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_RU / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback(en2ru: dict[str, str]) -> list[str]:
    """Keep tl/russian strings for any leftover _() lookups."""
    TL_RU.mkdir(parents=True, exist_ok=True)
    # remove old string chunks first
    for p in TL_RU.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2ru.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_RU / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated strings chunk {i // chunk}",
            "translate russian strings:",
            "",
        ]
        for en, ru in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(ru)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def neutralize_bootstrap(tldir: Path, langname: str) -> None:
    """Rewrite a tl/<lang>/00_language.rpy so it does NOT force change_language.
    Keeps font styling available; used for the language(s) that are not the active baked one."""
    if not tldir.exists():
        return
    (tldir / "00_language.rpy").write_text(
        f"""# Neutralized {langname} bootstrap (not the active baked language)
translate {langname} python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )


def write_es_bootstrap() -> None:
    TL_ES.mkdir(parents=True, exist_ok=True)
    (TL_ES / "00_language.rpy").write_text(
        """# Baked-ES install: force spanish + fonts
init 1 python:
    try:
        renpy.change_language("spanish")
    except Exception:
        try:
            _preferences.language = "spanish"
        except Exception:
            pass

translate spanish python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate spanish style default:
    font "DejaVuSans.ttf"

translate spanish style say_dialogue:
    font "DejaVuSans.ttf"

translate spanish style say_label:
    font "DejaVuSans.ttf"

translate spanish style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_ES / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_es(en2es: dict[str, str]) -> list[str]:
    """tl/spanish strings for leftover _() lookups / UI."""
    TL_ES.mkdir(parents=True, exist_ok=True)
    for p in TL_ES.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2es.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_ES / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated ES strings chunk {i // chunk}",
            "translate spanish strings:",
            "",
        ]
        for en, es in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(es)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def write_uk_bootstrap() -> None:
    TL_UK.mkdir(parents=True, exist_ok=True)
    (TL_UK / "00_language.rpy").write_text(
        """# Baked-UK install: force ukrainian + fonts
init 1 python:
    try:
        renpy.change_language("ukrainian")
    except Exception:
        try:
            _preferences.language = "ukrainian"
        except Exception:
            pass

translate ukrainian python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate ukrainian style default:
    font "DejaVuSans.ttf"

translate ukrainian style say_dialogue:
    font "DejaVuSans.ttf"

translate ukrainian style say_label:
    font "DejaVuSans.ttf"

translate ukrainian style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_UK / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_uk(en2uk: dict) -> list:
    """tl/ukrainian strings for leftover _() lookups / UI."""
    TL_UK.mkdir(parents=True, exist_ok=True)
    for p in TL_UK.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2uk.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_UK / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated UK strings chunk {i // chunk}",
            "translate ukrainian strings:",
            "",
        ]
        for en, uk in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(uk)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def write_fr_bootstrap() -> None:
    TL_FR.mkdir(parents=True, exist_ok=True)
    (TL_FR / "00_language.rpy").write_text(
        """# Baked-FR install: force french + fonts
init 1 python:
    try:
        renpy.change_language("french")
    except Exception:
        try:
            _preferences.language = "french"
        except Exception:
            pass

translate french python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate french style default:
    font "DejaVuSans.ttf"

translate french style say_dialogue:
    font "DejaVuSans.ttf"

translate french style say_label:
    font "DejaVuSans.ttf"

translate french style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_FR / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_fr(en2fr: dict) -> list:
    """tl/french strings for leftover _() lookups / UI."""
    TL_FR.mkdir(parents=True, exist_ok=True)
    for p in TL_FR.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2fr.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_FR / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated FR strings chunk {i // chunk}",
            "translate french strings:",
            "",
        ]
        for en, fr in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(fr)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def write_de_bootstrap() -> None:
    TL_DE.mkdir(parents=True, exist_ok=True)
    (TL_DE / "00_language.rpy").write_text(
        """# Baked-DE install: force german + fonts
init 1 python:
    try:
        renpy.change_language("german")
    except Exception:
        try:
            _preferences.language = "german"
        except Exception:
            pass

translate german python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate german style default:
    font "DejaVuSans.ttf"

translate german style say_dialogue:
    font "DejaVuSans.ttf"

translate german style say_label:
    font "DejaVuSans.ttf"

translate german style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_DE / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_de(en2de: dict) -> list:
    """tl/german strings for leftover _() lookups / UI."""
    TL_DE.mkdir(parents=True, exist_ok=True)
    for p in TL_DE.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2de.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_DE / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated DE strings chunk {i // chunk}",
            "translate german strings:",
            "",
        ]
        for en, de in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(de)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def neutralize_all_tl() -> None:
    """Neutralize every installed tl/<lang>/00_language.rpy so none forces a language.
    The active install re-writes its own forcing bootstrap afterwards."""
    tl_root = GAME / "tl"
    if not tl_root.exists():
        return
    for d in sorted(tl_root.iterdir()):
        if d.is_dir() and d.name != "None" and (d / "00_language.rpy").exists():
            neutralize_bootstrap(d, d.name)


def write_pl_bootstrap() -> None:
    TL_PL.mkdir(parents=True, exist_ok=True)
    (TL_PL / "00_language.rpy").write_text(
        """# Baked-PL install: force polish + fonts
init 1 python:
    try:
        renpy.change_language("polish")
    except Exception:
        try:
            _preferences.language = "polish"
        except Exception:
            pass

translate polish python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate polish style default:
    font "DejaVuSans.ttf"

translate polish style say_dialogue:
    font "DejaVuSans.ttf"

translate polish style say_label:
    font "DejaVuSans.ttf"

translate polish style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_PL / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_pl(en2pl: dict) -> list:
    """tl/polish strings for leftover _() lookups / UI."""
    TL_PL.mkdir(parents=True, exist_ok=True)
    for p in TL_PL.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2pl.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_PL / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated PL strings chunk {i // chunk}",
            "translate polish strings:",
            "",
        ]
        for en, pl in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(pl)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def write_zh_bootstrap() -> None:
    TL_ZH.mkdir(parents=True, exist_ok=True)
    (TL_ZH / "00_language.rpy").write_text(
        """# Baked-ZH install: force chinese + fonts
init 1 python:
    try:
        renpy.change_language("chinese")
    except Exception:
        try:
            _preferences.language = "chinese"
        except Exception:
            pass

translate chinese python:
    gui.language = "unicode"
    gui.text_font = "msyh.ttc"
    gui.name_text_font = "msyh.ttc"
    gui.interface_text_font = "msyh.ttc"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate chinese style default:
    font "msyh.ttc"

translate chinese style say_dialogue:
    font "msyh.ttc"

translate chinese style say_label:
    font "msyh.ttc"

translate chinese style input:
    font "msyh.ttc"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_ZH / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_zh(en2zh: dict) -> list:
    """tl/chinese strings for leftover _() lookups / UI."""
    TL_ZH.mkdir(parents=True, exist_ok=True)
    for p in TL_ZH.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2zh.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_ZH / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated ZH strings chunk {i // chunk}",
            "translate chinese strings:",
            "",
        ]
        for en, zh in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(zh)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def write_tr_bootstrap() -> None:
    TL_TR.mkdir(parents=True, exist_ok=True)
    (TL_TR / "00_language.rpy").write_text(
        """# Baked-TR install: force turkish + fonts
init 1 python:
    try:
        renpy.change_language("turkish")
    except Exception:
        try:
            _preferences.language = "turkish"
        except Exception:
            pass

translate turkish python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate turkish style default:
    font "DejaVuSans.ttf"

translate turkish style say_dialogue:
    font "DejaVuSans.ttf"

translate turkish style say_label:
    font "DejaVuSans.ttf"

translate turkish style input:
    font "DejaVuSans.ttf"
""",
        encoding="utf-8",
        newline="\n",
    )
    (TL_TR / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_tr(en2tr: dict) -> list:
    """tl/turkish strings for leftover _() lookups / UI."""
    TL_TR.mkdir(parents=True, exist_ok=True)
    for p in TL_TR.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(en2tr.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = TL_TR / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated TR strings chunk {i // chunk}",
            "translate turkish strings:",
            "",
        ]
        for en, tr in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(tr)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def disable_multilang_runtime() -> None:
    """Remove broken runtime multilang so it cannot interfere."""
    for name in [
        "rupatch_multilang.rpy",
        "rupatch_multilang.rpyc",
        "rupatch_en_ru.json",
    ]:
        p = GAME / name
        if p.exists():
            # keep dict as backup outside game
            if name.endswith(".json"):
                bak = WORK / name
                shutil.copy2(p, bak)
            p.unlink()
            print("REMOVED", name)
    neutralize_all_tl()


def clear_cache() -> int:
    n = 0
    cache = GAME / "cache"
    if cache.exists():
        for p in cache.glob("*.rpyb"):
            p.unlink()
            n += 1
    if TL_RU.exists():
        for p in TL_RU.glob("*.rpyc"):
            p.unlink()
            n += 1
    if TL_ES.exists():
        for p in TL_ES.glob("*.rpyc"):
            p.unlink()
            n += 1
    if TL_UK.exists():
        for p in TL_UK.glob("*.rpyc"):
            p.unlink()
            n += 1
    if TL_FR.exists():
        for p in TL_FR.glob("*.rpyc"):
            p.unlink()
            n += 1
    if TL_DE.exists():
        for p in TL_DE.glob("*.rpyc"):
            p.unlink()
            n += 1
    tl_root = GAME / "tl"
    if tl_root.exists():
        for d in tl_root.iterdir():
            if d.is_dir():
                for p in d.glob("*.rpyc"):
                    p.unlink()
                    n += 1
    for p in GAME.glob("*.rpyc"):
        p.unlink()
        n += 1
    return n


def install_english() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        dst = GAME / src.name
        text = src.read_text(encoding="utf-8")
        # keep cyrillic-capable font even in EN
        text = text.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        text = text.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst.write_text(text, encoding="utf-8", newline="\n")
        written.append(src.name)
        print("EN", src.name)
    disable_multilang_runtime()
    # neutralize forced russian bootstrap
    if TL_RU.exists():
        (TL_RU / "00_language.rpy").write_text(
            """# English install: do not force language
# Keep font styles available if user switches manually later
translate russian python:
    gui.language = "unicode"
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
""",
            encoding="utf-8",
            newline="\n",
        )
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_UK, "ukrainian")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    ensure_dejavu()
    cleared = clear_cache()
    # try set preference language to None by writing a tiny helper? skip — EN is baked
    return {"lang": "en", "scripts": written, "cache_cleared": cleared}


def install_russian() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2ru = load_en2ru()
    print(f"dict {len(en2ru)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2ru, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"RU {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_ru_bootstrap()
    str_paths = write_strings_fallback(en2ru)
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_UK, "ukrainian")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "ru",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2ru),
    }


def install_spanish() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2es = load_en2es()
    print(f"dict {len(en2es)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2es, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"ES {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_es_bootstrap()
    str_paths = write_strings_fallback_es(en2es)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_UK, "ukrainian")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "es",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2es),
    }


def install_ukrainian() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2uk = load_en2uk()
    print(f"dict {len(en2uk)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2uk, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"UK {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_uk_bootstrap()
    str_paths = write_strings_fallback_uk(en2uk)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "uk",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2uk),
    }


def install_french() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2fr = load_en2fr()
    print(f"dict {len(en2fr)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2fr, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"FR {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_fr_bootstrap()
    str_paths = write_strings_fallback_fr(en2fr)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_UK, "ukrainian")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "fr",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2fr),
    }


def install_german() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2de = load_en2de()
    print(f"dict {len(en2de)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2de, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"DE {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_de_bootstrap()
    str_paths = write_strings_fallback_de(en2de)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_FR, "french")
    cleared = clear_cache()
    return {
        "lang": "de",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2de),
    }


def install_polish() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2pl = load_en2pl()
    print(f"dict {len(en2pl)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2pl, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"PL {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_pl_bootstrap()
    str_paths = write_strings_fallback_pl(en2pl)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "pl",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2pl),
    }


def install_chinese() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2zh = load_en2zh()
    print(f"dict {len(en2zh)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2zh, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "msyh.ttc")
        new = new.replace("VanillaExtractRegular.ttf", "msyh.ttc")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"ZH {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_zh_bootstrap()
    str_paths = write_strings_fallback_zh(en2zh)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "zh",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2zh),
    }


def install_turkish() -> dict:
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    en2tr = load_en2tr()
    print(f"dict {len(en2tr)}")
    totals = Counter()
    per_file = {}
    written = []
    for src in sorted(EXTRACT.glob("*.rpy")):
        raw = src.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, en2tr, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        new = new.replace("VanillaExtractRegular.ttf", "DejaVuSans.ttf")
        dst = GAME / src.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(src.name)
        per_file[src.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"TR {src.name}: replaced={stats['replaced']} kept={stats['kept']} protected={stats['protected']}")
    disable_multilang_runtime()
    ensure_dejavu()
    write_tr_bootstrap()
    str_paths = write_strings_fallback_tr(en2tr)
    neutralize_bootstrap(TL_RU, "russian")
    neutralize_bootstrap(TL_ES, "spanish")
    neutralize_bootstrap(TL_FR, "french")
    neutralize_bootstrap(TL_DE, "german")
    cleared = clear_cache()
    return {
        "lang": "tr",
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(en2tr),
    }


# ---------------------------------------------------------------------------
# Generic language engine
#
# The eight install_<lang>() triples above differ only in: tl folder, Ren'Py
# language name, font, and progress file. New languages are added as one row
# in LANG_SPECS instead of another ~125 lines of copy.
#
# Fonts: DejaVuSans covers Latin and Cyrillic. Japanese and Korean use Noto
# (SIL OFL 1.1), bundled in game/ by _tools/provision_fonts.py --noto, so those
# packs are NOT Windows-dependent. Chinese still relies on bundled msyh.ttc,
# which is a Microsoft font and therefore private-use only.
# ---------------------------------------------------------------------------

LANG_SPECS = {
    "pt": {"folder": "portuguese", "renpy": "portuguese", "font": "DejaVuSans.ttf",
           "work": "work_pt", "progress": "progress_pt.json", "display": "Portugues"},
    "ja": {"folder": "japanese", "renpy": "japanese", "font": "NotoSansJP-Regular.otf",
           "work": "work_ja", "progress": "progress_ja.json", "display": "Japanese"},
    "ko": {"folder": "korean", "renpy": "korean", "font": "NotoSansKR-Regular.otf",
           "work": "work_ko", "progress": "progress_ko.json", "display": "Korean"},
}


def spec_tl(code: str) -> Path:
    return GAME / "tl" / LANG_SPECS[code]["folder"]


def spec_progress(code: str) -> Path:
    s = LANG_SPECS[code]
    return STR / s["work"] / s["progress"]


def load_pairs(code: str) -> dict:
    """en -> translation, same contract as load_en2ru: abort if anything is missing."""
    p = spec_progress(code)
    if not p.is_file():
        raise SystemExit(f"missing {p}")
    cat = json.loads((STR / "catalog_translate.json").read_text(encoding="utf-8"))
    prog = json.loads(p.read_text(encoding="utf-8"))
    out: dict = {}
    missing = 0
    for row in cat:
        en = row["source"]
        val = prog.get(row["id"], "")
        if not isinstance(val, str) or not val.strip():
            missing += 1
            continue
        if en not in out:
            out[en] = val
    if missing:
        raise SystemExit(f"{LANG_SPECS[code]['progress']} missing {missing} translations")
    return out


def write_bootstrap_generic(code: str) -> None:
    s = LANG_SPECS[code]
    tl, lang, font = spec_tl(code), s["renpy"], s["font"]
    tl.mkdir(parents=True, exist_ok=True)
    (tl / "00_language.rpy").write_text(
        f"""# Baked-{code.upper()} install: force {lang} + fonts
init 1 python:
    try:
        renpy.change_language("{lang}")
    except Exception:
        try:
            _preferences.language = "{lang}"
        except Exception:
            pass

translate {lang} python:
    gui.language = "unicode"
    gui.text_font = "{font}"
    gui.name_text_font = "{font}"
    gui.interface_text_font = "{font}"
    gui.button_text_font = gui.interface_text_font
    gui.choice_button_text_font = gui.text_font

translate {lang} style default:
    font "{font}"

translate {lang} style say_dialogue:
    font "{font}"

translate {lang} style say_label:
    font "{font}"

translate {lang} style input:
    font "{font}"
""",
        encoding="utf-8",
        newline="\n",
    )
    (tl / "fonts.rpy").write_text(
        "# Fonts set in 00_language.rpy\n",
        encoding="utf-8",
    )


def write_strings_fallback_generic(code: str, mapping: dict) -> list:
    """tl/<lang> strings for leftover _() lookups / UI."""
    s = LANG_SPECS[code]
    tl, lang = spec_tl(code), s["renpy"]
    tl.mkdir(parents=True, exist_ok=True)
    for p in tl.glob("strings_*.rpy"):
        p.unlink()
    items = sorted(mapping.items(), key=lambda x: x[0])
    paths = []
    chunk = 4000
    for i in range(0, len(items), chunk):
        part = items[i : i + chunk]
        fn = tl / f"strings_{i // chunk:02d}.rpy"
        lines = [
            f"# Generated {code.upper()} strings chunk {i // chunk}",
            f"translate {lang} strings:",
            "",
        ]
        for en, tx in part:
            lines.append(f'    old "{renpy_escape(en)}"')
            lines.append(f'    new "{renpy_escape(tx)}"')
            lines.append("")
        fn.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        paths.append(str(fn))
    return paths


def install_generic(code: str) -> dict:
    if code not in LANG_SPECS:
        raise SystemExit(f"no LANG_SPECS entry for {code!r}")
    if not EXTRACT.exists():
        raise SystemExit(f"missing {EXTRACT}")
    s = LANG_SPECS[code]
    font = s["font"]

    mapping = load_pairs(code)
    print(f"dict {len(mapping)}")
    totals = Counter()
    per_file = {}
    written = []
    for srcf in sorted(EXTRACT.glob("*.rpy")):
        raw = srcf.read_text(encoding="utf-8")
        stats = Counter()
        new = translate_file_text(raw, mapping, stats)
        new = new.replace("fonts/VanillaExtractRegular.ttf", font)
        new = new.replace("VanillaExtractRegular.ttf", font)
        dst = GAME / srcf.name
        dst.write_text(new, encoding="utf-8", newline="\n")
        written.append(srcf.name)
        per_file[srcf.name] = dict(stats)
        for k, v in stats.items():
            totals[k] += v
        print(f"{code.upper()} {srcf.name}: replaced={stats['replaced']} "
              f"kept={stats['kept']} protected={stats['protected']}")

    disable_multilang_runtime()   # also neutralises every tl/<lang> bootstrap
    ensure_dejavu()
    write_bootstrap_generic(code)
    str_paths = write_strings_fallback_generic(code, mapping)
    cleared = clear_cache()
    return {
        "lang": code,
        "scripts": written,
        "totals": dict(totals),
        "per_file": per_file,
        "strings_files": len(str_paths),
        "cache_cleared": cleared,
        "dict": len(mapping),
    }


# code -> (tl folder, display name, work dir, progress file)
#
# A language is installable when its progress_<lang>.json exists - that is what
# load_en2XX() reads. game/tl/<folder> is the *output* of baking and is created by
# the installer, so it must NOT be used as a prerequisite.
LANG_DIRS = {
    "ru": ("russian",   "Русский",    "work",    "progress.json"),
    "uk": ("ukrainian", "Українська", "work_uk", "progress_uk.json"),
    "de": ("german",    "Deutsch",    "work_de", "progress_de.json"),
    "fr": ("french",    "Français",   "work_fr", "progress_fr.json"),
    "pl": ("polish",    "Polski",     "work_pl", "progress_pl.json"),
    "zh": ("chinese",   "中文",        "work_zh", "progress_zh.json"),
    "es": ("spanish",   "Español",    "work_es", "progress_es.json"),
    "tr": ("turkish",   "Türkçe",     "work_tr", "progress_tr.json"),
    "pt": ("portuguese", "Português",  "work_pt", "progress_pt.json"),
    "ja": ("japanese",  "日本語",       "work_ja", "progress_ja.json"),
    "ko": ("korean",    "한국어",       "work_ko", "progress_ko.json"),
}

LANG_ALIASES = {
    "r": "ru", "rus": "ru", "рус": "ru",
    "ukr": "uk", "укр": "uk",
    "ger": "de", "deu": "de",
    "fre": "fr", "fra": "fr",
    "pol": "pl",
    "chi": "zh", "cn": "zh",
    "esp": "es", "espanol": "es",
    "tur": "tr",
    "por": "pt", "pt-br": "pt", "pt-pt": "pt",
    "jp": "ja", "jpn": "ja",
    "kor": "ko",
}


def has_source(code: str) -> bool:
    """True when the translation data for this language is present."""
    tl, label, wd, pf = LANG_DIRS[code]
    return (STR / wd / pf).is_file()


def is_baked(code: str) -> bool:
    """True when a pack has already been generated under game/tl."""
    return (GAME / "tl" / LANG_DIRS[code][0]).is_dir()


def available_langs() -> list:
    return [c for c in LANG_DIRS if has_source(c)]


def prompt_lang() -> str:
    avail = available_langs()
    print()
    print("Special Harem Class — language install")
    for i, code in enumerate(avail, 1):
        tag = "" if is_baked(code) else "   [not baked yet]"
        print(f"  {i}) {LANG_DIRS[code][1]}  (bake {code.upper()} into scripts){tag}")
    en_choice = len(avail) + 1
    print(f"  {en_choice}) English  (restore original scripts)")

    missing = [c for c in LANG_DIRS if c not in avail]
    if missing:
        print()
        for c in missing:
            tl, label, wd, pf = LANG_DIRS[c]
            print(f"  no data for {label}: {wd}/{pf} missing")
    print()

    while True:
        c = input(f"Choose [1-{en_choice}]: ").strip().lower()
        if c.isdigit():
            n = int(c)
            if 1 <= n <= len(avail):
                return avail[n - 1]
            if n == en_choice:
                return "en"
        if c in ("en", "eng", "english", "e"):
            return "en"
        code = LANG_ALIASES.get(c, c)
        if code in avail:
            return code
        for k, (tl, label, wd, pf) in LANG_DIRS.items():
            if c in (tl, label.lower()) and k in avail:
                return k
        print(f"Enter a number from 1 to {en_choice}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Install preferred language (baked)")
    ap.add_argument("--lang", choices=["ru", "en", "es", "uk", "fr", "de", "russian", "english", "spanish", "ukrainian", "french", "german", "pl", "polish", "zh", "chinese", "tr", "turkish", "pt", "portuguese", "ja", "japanese", "ko", "korean"], default=None)
    ap.add_argument("--no-prompt", action="store_true", help="require --lang")
    args = ap.parse_args(argv)

    lang = args.lang
    if lang in ("russian",):
        lang = "ru"
    if lang in ("english",):
        lang = "en"
    if lang in ("spanish",):
        lang = "es"
    if lang in ("ukrainian",):
        lang = "uk"
    if lang in ("french",):
        lang = "fr"
    if lang in ("german",):
        lang = "de"
    if lang in ("polish",):
        lang = "pl"
    if lang in ("chinese",):
        lang = "zh"
    if lang in ("turkish",):
        lang = "tr"
    if lang in ("portuguese",):
        lang = "pt"
    if lang in ("japanese",):
        lang = "ja"
    if lang in ("korean",):
        lang = "ko"
    if not lang:
        if args.no_prompt:
            print("ERROR: --lang required with --no-prompt")
            return 2
        lang = prompt_lang()

    # pre-flight against the translation data, not against the baked output
    if lang != "en" and lang in LANG_DIRS and not has_source(lang):
        tl, label, wd, pf = LANG_DIRS[lang]
        print(f"ERROR: no translation data for {label} - {wd}/{pf} is missing.")
        avail = available_langs()
        print("       available: " + (", ".join(avail) if avail else "none"))
        return 3

    t0 = time.time()
    if lang == "ru":
        result = install_russian()
    elif lang == "es":
        result = install_spanish()
    elif lang == "uk":
        result = install_ukrainian()
    elif lang == "fr":
        result = install_french()
    elif lang == "de":
        result = install_german()
    elif lang == "pl":
        result = install_polish()
    elif lang == "zh":
        result = install_chinese()
    elif lang == "tr":
        result = install_turkish()
    elif lang in LANG_SPECS:
        result = install_generic(lang)
    else:
        result = install_english()
    result["elapsed_sec"] = round(time.time() - t0, 2)
    result["ok"] = True
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    # marker for current install
    (GAME / "rupatch_installed_language.txt").write_text(
        f"{lang}\ninstalled_by=install_preferred_language.py\n",
        encoding="utf-8",
    )
    print()
    print("OK installed language:", lang)
    print("Report:", REPORT)
    print("Restart the game completely.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())