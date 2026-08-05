# shc_i18n.rpy — live in-game language switching (Special Harem Class i18n)
#
# Sarah's House architecture, ported to Ren'Py: the game keeps running its
# original English scripts, and this mod swaps every string with its
# translation at the moment it is rendered. Game logic never sees a translated
# string, nothing is written to game files, and switching is instant — no
# installers, no restart. Fonts are swapped per language through Ren'Py's own
# config.font_replacement_map.
#
# The dictionaries are the same ones the legacy INSTALL_*.bat path uses:
# _extract/strings/catalog_translate.json + progress_<lang>.json.

init -10 python:
    import os as _rp_os
    import sys as _rp_sys
    import types as _rp_types

    # The translation dict must NOT live in the store: Ren'Py resets the store
    # to its post-init state on new game / load / rollback, which silently
    # reverted every language switch after the first one. A plain module is
    # outside the store and outside rollback.
    if "shc_i18n_rt" not in _rp_sys.modules:
        try:
            _rp_sys.modules["shc_i18n_rt"] = _rp_types.ModuleType("shc_i18n_rt".encode("ascii"))
        except TypeError:
            _rp_sys.modules["shc_i18n_rt"] = _rp_types.ModuleType("shc_i18n_rt")
    _i18n_rt = _rp_sys.modules["shc_i18n_rt"]
    if not hasattr(_i18n_rt, "d"):
        _i18n_rt.d = {}
    import json as _rp_json

    I18N_LANGS = [
        ("en", u"English",    u"original"),
        ("ru", u"Русский",    u"Russian"),
        ("uk", u"Українська", u"Ukrainian"),
        ("de", u"Deutsch",    u"German"),
        ("es", u"Español",    u"Spanish"),
        ("fr", u"Français",   u"French"),
        ("pl", u"Polski",     u"Polski"),
        ("pt", u"Português",  u"Portuguese"),
        ("tr", u"Türkçe",     u"Turkish"),
        ("zh", u"中文",        u"Chinese"),
        ("ja", u"日本語",      u"Japanese"),
        ("ko", u"한국어",      u"Korean"),
    ]

    I18N_NATIVE = dict((c, n) for c, n, e in I18N_LANGS)

    _I18N_UI_FONT = {
        "zh": "msyh.ttc",
        "ja": "NotoSansJP-Regular.otf",
        "ko": "NotoSansKR-Regular.otf",
    }

    def i18n_font(code):
        return _I18N_UI_FONT.get(code, "DejaVuSans.ttf")

    I18N_T = {
        "en": {"title": u"Choose your language", "confirm": u"Confirm",
               "note": u"Applies instantly — you can change it anytime", "button": u"Language"},
        "ru": {"title": u"Выберите язык", "confirm": u"Подтвердить",
               "note": u"Применяется сразу — язык можно менять в любой момент", "button": u"Язык"},
        "uk": {"title": u"Оберіть мову", "confirm": u"Підтвердити",
               "note": u"Застосовується одразу — мову можна змінювати будь-коли", "button": u"Мова"},
        "de": {"title": u"Sprache wählen", "confirm": u"Bestätigen",
               "note": u"Wirkt sofort — die Sprache lässt sich jederzeit ändern", "button": u"Sprache"},
        "es": {"title": u"Elige tu idioma", "confirm": u"Confirmar",
               "note": u"Se aplica al instante — puedes cambiarlo cuando quieras", "button": u"Idioma"},
        "fr": {"title": u"Choisissez votre langue", "confirm": u"Confirmer",
               "note": u"Appliqué instantanément — changez de langue à tout moment", "button": u"Langue"},
        "pl": {"title": u"Wybierz język", "confirm": u"Potwierdź",
               "note": u"Działa od razu — język można zmienić w każdej chwili", "button": u"Język"},
        "pt": {"title": u"Escolha seu idioma", "confirm": u"Confirmar",
               "note": u"Aplica na hora — dá para trocar quando quiser", "button": u"Idioma"},
        "tr": {"title": u"Dilinizi seçin", "confirm": u"Onayla",
               "note": u"Anında uygulanır — dili istediğin zaman değiştirebilirsin", "button": u"Dil"},
        "zh": {"title": u"选择你的语言", "confirm": u"确认",
               "note": u"立即生效——随时可以更换语言", "button": u"语言"},
        "ja": {"title": u"言語を選択", "confirm": u"決定",
               "note": u"即時反映 — いつでも変更できます", "button": u"言語"},
        "ko": {"title": u"언어를 선택하세요", "confirm": u"확인",
               "note": u"즉시 적용 — 언제든 바꿀 수 있습니다", "button": u"언어"},
    }

    _RP_WORK = {
        "ru": ("work", "progress.json"),
        "uk": ("work_uk", "progress_uk.json"),
        "de": ("work_de", "progress_de.json"),
        "es": ("work_es", "progress_es.json"),
        "fr": ("work_fr", "progress_fr.json"),
        "pl": ("work_pl", "progress_pl.json"),
        "pt": ("work_pt", "progress_pt.json"),
        "tr": ("work_tr", "progress_tr.json"),
        "zh": ("work_zh", "progress_zh.json"),
        "ja": ("work_ja", "progress_ja.json"),
        "ko": ("work_ko", "progress_ko.json"),
    }

    # in-game text font per language: the game's own face has Latin only
    _RP_GAME_FONT = {
        "zh": "msyh.ttc",
        "ja": "NotoSansJP-Regular.otf",
        "ko": "NotoSansKR-Regular.otf",
    }

    _i18n_catalog = None

    def i18n_current_lang():
        try:
            return persistent.i18n_lang
        except Exception:
            return None

    def _i18n_strings_dir():
        return _rp_os.path.join(config.basedir, "_extract", "strings")

    def i18n_available():
        """Mod is usable only when the translation data is present."""
        return _rp_os.path.isfile(_rp_os.path.join(_i18n_strings_dir(),
                                                   "catalog_translate.json"))

    def _i18n_load_catalog():
        global _i18n_catalog
        if _i18n_catalog is None:
            p = _rp_os.path.join(_i18n_strings_dir(), "catalog_translate.json")
            with open(p, "r", encoding="utf-8") as f:
                _i18n_catalog = _rp_json.load(f)
        return _i18n_catalog

    def _i18n_build_dict(code):
        wd, pf = _RP_WORK[code]
        p = _rp_os.path.join(_i18n_strings_dir(), wd, pf)
        with open(p, "r", encoding="utf-8") as f:
            prog = _rp_json.load(f)
        d = {}
        for row in _i18n_load_catalog():
            en = row["source"]
            v = prog.get(row["id"], u"")
            if isinstance(v, str) and v.strip() and en not in d:
                d[en] = v
        return d

    def _i18n_set_fonts(code):
        fmap = config.font_replacement_map
        fmap.clear()
        if code == "en":
            return
        tgt = _RP_GAME_FONT.get(code, "DejaVuSans.ttf")
        for b in (False, True):
            for i in (False, True):
                fmap[("fonts/VanillaExtractRegular.ttf", b, i)] = (tgt, b, i)
                fmap[("VanillaExtractRegular.ttf", b, i)] = (tgt, b, i)
                if tgt != "DejaVuSans.ttf":
                    fmap[("DejaVuSans.ttf", b, i)] = (tgt, b, i)

    # code -> the tl/ folder name = Ren'Py language name
    _RP_RENPY_LANG = {
        "ru": "russian", "uk": "ukrainian", "de": "german", "es": "spanish",
        "fr": "french", "pl": "polish", "pt": "portuguese", "tr": "turkish",
        "zh": "chinese", "ja": "japanese", "ko": "korean",
    }

    def i18n_set_language(code, at_init=False):
        if code == "en":
            _i18n_rt.d = {}
        else:
            try:
                _i18n_rt.d = _i18n_build_dict(code)
            except Exception as e:
                try:
                    renpy.display.log.write("i18n: dict load failed: %r" % e)
                except Exception:
                    pass
                _i18n_rt.d = {}
                code = "en"
        _i18n_set_fonts(code)
        persistent.i18n_lang = code
        if not at_init:
            # interface strings go through Ren'Py's own string translation
            # tables (game/tl/<lang>/strings_*.rpy) — change_language applies
            # them everywhere and rebuilds styles, instantly
            try:
                renpy.change_language(_RP_RENPY_LANG.get(code))
            except Exception as e:
                try:
                    renpy.display.log.write("i18n: change_language failed: %r" % e)
                except Exception:
                    pass
            renpy.restart_interaction()

    def i18n_apply(code):
        i18n_set_language(code)
        renpy.hide_screen("i18n_picker")
        renpy.restart_interaction()

    def i18n_button_label():
        return I18N_NATIVE.get(i18n_current_lang() or "en", u"Language")

    # everything is designed at 1920x1080; scale to the game's virtual resolution
    def rup_sc(v):
        return int(round(v * config.screen_width / 1920.0))

    # ------------------------------------------------------------------ hooks
    # 1) Dialogue + choice menus: config.say_menu_text_filter is the documented
    #    Ren'Py hook that every say/menu string passes through before display.
    #    This is the same seam auto-translator mods use.
    _i18n_prev_filter = getattr(config, "say_menu_text_filter", None)

    def _i18n_say_filter(s):
        if _i18n_prev_filter is not None:
            try:
                s = _i18n_prev_filter(s)
            except Exception:
                pass
        d = _i18n_rt.d
        if d and isinstance(s, str):
            r = d.get(s)
            if r is not None:
                return r
            r = d.get(s.strip())
            if r is not None:
                return r
        return s

    config.say_menu_text_filter = _i18n_say_filter

    # 2) Interface strings (menu buttons, settings, tooltips) are handled by
    #    Ren'Py's own string translation tables in game/tl/<lang>/strings_*.rpy —
    #    i18n_set_language() activates them with renpy.change_language().

init 999 python:
    # migrate the setting from earlier dev builds
    if persistent.i18n_lang is None and getattr(persistent, "rupatch_lang", None):
        persistent.i18n_lang = getattr(persistent, "rupatch_lang")

    # restore the chosen language on every start, before anything renders
    if i18n_available() and i18n_current_lang() not in (None, "en"):
        i18n_set_language(i18n_current_lang(), at_init=True)

init python:
    # always_shown_screens renders at the main menu too; overlay_screens does not
    config.always_shown_screens.append("i18n_lang_overlay")


screen i18n_lang_overlay():
    zorder 190

    # a live hotkey so the picker can be opened from inside the game too
    if i18n_available():
        key "K_l" action Show("i18n_picker")

    if main_menu and i18n_available() and not renpy.get_screen("i18n_picker"):
        if i18n_current_lang() is None:
            timer 0.4 action Show("i18n_picker")
        else:
            textbutton i18n_button_label():
                xpos rup_sc(28)
                ypos 0.962
                yanchor 1.0
                action Show("i18n_picker")
                text_font i18n_font(i18n_current_lang() or "en")
                text_size rup_sc(24)
                text_color "#ffffffdd"
                text_hover_color "#ffffff"
                padding (rup_sc(30), rup_sc(12))
                background Frame("i18n/pill_dark.png", 22, 22)
                hover_background Frame("i18n/pill_dark_hover.png", 22, 22)


screen i18n_picker():
    modal True
    zorder 200

    add Transform("i18n/bg.jpg", xysize=(config.screen_width, config.screen_height), fit="cover")

    default focused = (i18n_current_lang() or "en")

    $ _T = I18N_T.get(focused, I18N_T["en"])
    $ _f = i18n_font(focused)
    $ _tw = rup_sc(300)
    $ _th = rup_sc(188)

    key "game_menu" action NullAction()

    if i18n_current_lang() is None and _rp_os.environ.get("SHC_I18N_AUTOTEST"):
        timer 1.5 action Function(i18n_apply, _rp_os.environ.get("SHC_I18N_AUTOTEST"))

    vbox:
        xalign .5
        ypos rup_sc(56)
        spacing rup_sc(10)
        text "SPECIAL HAREM CLASS  ·  I18N":
            xalign .5
            size rup_sc(22)
            color "#ff77d9"
            kerning rup_sc(4)
            outlines [(2, "#00000070", 0, 1)]
        text _T["title"]:
            xalign .5
            font _f
            size rup_sc(56)
            color "#ffffff"
            outlines [(rup_sc(3), "#00000090", 0, rup_sc(2))]

    grid 4 3:
        xalign .5
        yalign .56
        spacing rup_sc(26)
        for code, native, eng in I18N_LANGS:
            imagebutton:
                idle Transform("i18n/tile_%s.png" % code, xysize=(_tw, _th))
                hover Transform("i18n/tile_%s_h.png" % code, xysize=(_tw, _th))
                selected_idle Transform("i18n/tile_%s_s.png" % code, xysize=(_tw, _th))
                selected_hover Transform("i18n/tile_%s_s.png" % code, xysize=(_tw, _th))
                selected (focused == code)
                action If(focused == code,
                          true=Function(i18n_apply, code),
                          false=SetScreenVariable("focused", code))

    vbox:
        xalign .5
        yalign .96
        spacing rup_sc(10)
        textbutton _T["confirm"]:
            xalign .5
            action Function(i18n_apply, focused)
            text_font _f
            text_size rup_sc(28)
            text_color "#3a0428"
            text_hover_color "#1c0214"
            padding (rup_sc(46), rup_sc(14))
            background Frame("i18n/pill.png", 22, 22)
            hover_background Frame("i18n/pill_hover.png", 22, 22)
        text _T["note"]:
            xalign .5
            font _f
            size rup_sc(21)
            color "#ffffffb4"
            outlines [(2, "#00000070", 0, 1)]

    if i18n_current_lang() is not None:
        imagebutton:
            pos (0.974, 0.052)
            anchor (.5, .5)
            idle Transform("i18n/close.png", xysize=(rup_sc(64), rup_sc(64)))
            hover Transform("i18n/close_hover.png", xysize=(rup_sc(64), rup_sc(64)))
            action Hide("i18n_picker")
