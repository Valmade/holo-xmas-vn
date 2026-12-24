## Holo Christmas VN — Entrypoint, Character Defines & Route State
## Full 29,337-word Phase 4 story lives in game/script/{common,branch1,branch2,branch3,endings}.rpy.

## ============================================================
## Characters (ART_DIRECTION.md §1.2)
## ============================================================
define h = Character(_("Holo"), color="#e89b4c", callback=_holo_speak_cb)
define n = Character(None, what_color="#d9d2c5", what_italic=True)
define nvl_n = Character(None, kind=nvl, what_color="#f2ece1")
define inn = Character(_("Innkeeper"), color="#9cb2c9")
define priest = Character(_("Parish Priest"), color="#9cb2c9")

## ============================================================
## Route State Variables (SCRIPT_BIBLE.md §2)
## ============================================================
default common_tone = ""
default branch = ""
default b_mid = ""
default b_climax = ""

## ============================================================
## Main Entrypoint -> Phase 4 Common Route
## ============================================================
label start:
    $ common_tone = ""
    $ branch = ""
    $ b_mid = ""
    $ b_climax = ""
    jump common_start

## ============================================================
## 9/9 Completion Bonus Meta-Quip (ART_DIRECTION.md §1.5)
## ============================================================
label ending_complete_quip:
    scene bg_hearth_room with fade
    show vignette_scrim
    play music audio.bgm_christmas_morning fadein 1.0
    show holo hearth smug at stage_holo with dissolve
    h "Well, well—all nine winter roads walked from frost to hearth."
    show holo hearth soft at stage_holo with dissolve
    h "Even the bittersweet ones? You really are a stubbornly devoted sort."
    h "Then accept this wise wolf's rarest gift: sincere gratitude, with zero interest owed. Merry Christmas."
    return
