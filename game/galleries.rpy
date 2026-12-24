## Holo Christmas VN — 3x3 Ending Gallery (0/9) & 2x2 CG Gallery (0/4)

default persistent.endings_seen = set()
default persistent.unlocked_endings = set()
default persistent.unlocked_cgs = set()
default persistent.notified_endings = set()

init python:
    ENDINGS_CATALOG = [
        {
            "id": "e1a", "code": "1A", "branch": "B1 · Merchant's Bargain",
            "title": "Empty Ledger", "tier": "Bittersweet", "icon": "⚖",
            "hint": "Take the market path, then keep your guard up when the final wager comes due.",
            "quote": "A ledger balanced to the copper still leaves the hearth cold.",
            "replay": "ending_e1a",
        },
        {
            "id": "e1b", "code": "1B", "branch": "B1 · Merchant's Bargain",
            "title": "The Apple Tithe", "tier": "Normal · Comfy", "icon": "🍎",
            "hint": "Play along at the tavern market with warmth—or open up a little late.",
            "quote": "Three spiced apples a week until Epiphany, plus interest.",
            "replay": "ending_e1b",
        },
        {
            "id": "e1c", "code": "1C", "branch": "B1 · Merchant's Bargain",
            "title": "Partners in Profit", "tier": "Good", "icon": "✦",
            "hint": "Trust Holo's sharp eye at the market and stand beside her without irony.",
            "quote": "Two sharp minds, one warm mug, and a fair bargain struck.",
            "replay": "ending_e1c",
        },
        {
            "id": "e2a", "code": "2A", "branch": "B2 · Midnight Mass",
            "title": "Threshold of the Nave", "tier": "Bittersweet", "icon": "🕯",
            "hint": "Walk toward the chapel bells, then hesitate at the final threshold.",
            "quote": "Warm light spilled across the snow, waiting to be entered.",
            "replay": "ending_e2a",
        },
        {
            "id": "e2b", "code": "2B", "branch": "B2 · Midnight Mass",
            "title": "Silent Night, Wise Wolf", "tier": "Good · Wholesome", "icon": "🔔",
            "hint": "Join the parish candlelight Mass with quiet warmth and fellowship.",
            "quote": "Carols, warm bread, and an ancient wolf listening in peace.",
            "replay": "ending_e2b",
        },
        {
            "id": "e2c", "code": "2C", "branch": "B2 · Midnight Mass",
            "title": "Beneath the Star & Hearth", "tier": "True Waifu Ending", "icon": "★",
            "hint": "Follow the bells toward the chapel, and answer her with un-ironic devotion.",
            "quote": "Not a merchant's bargain—a promise of home, freely given.",
            "replay": "ending_e2c",
        },
        {
            "id": "e3a", "code": "3A", "branch": "B3 · Snowbound Nostalgia",
            "title": "Static on the CRT", "tier": "Melancholic", "icon": "❄",
            "hint": "Stay snowbound indoors and let late-night cynicism have the last word.",
            "quote": "Only a single red ribbon left by the latch at dawn.",
            "replay": "ending_e3a",
        },
        {
            "id": "e3b", "code": "3B", "branch": "B3 · Snowbound Nostalgia",
            "title": "Comfy Thread", "tier": "Normal · Comfy", "icon": "☕",
            "hint": "Keep the cocoa warm and the winter-night banter rolling until sunrise.",
            "quote": "Frost on the pane, warm mugs on the desk, and nowhere else to be.",
            "replay": "ending_e3b",
        },
        {
            "id": "e3c", "code": "3C", "branch": "B3 · Snowbound Nostalgia",
            "title": "Next Winter's Promise", "tier": "Good · Devoted", "icon": "🌾",
            "hint": "Stay by the hearth, set the irony down, and speak plainly about loneliness.",
            "quote": "Every winter the snow returns—and so will we.",
            "replay": "ending_e3c",
        },
    ]

    CGS_CATALOG = [
        {
            "id": "cg_01_first_snow", "short": "cg_01",
            "title": "I. First Snow & Spiced Apple",
            "caption": "Common Route (c03) — Hearth light catches her cloak and amber eyes by the frosted pane.",
        },
        {
            "id": "cg_02_apple_toast", "short": "cg_02",
            "title": "II. The Merchant's Apple Toast",
            "caption": "Branch 1 (b1_04 / e1c) — Steaming spiced cider raised across a lantern-lit tavern table.",
        },
        {
            "id": "cg_03_candlelight_nave", "short": "cg_03",
            "title": "III. Candlelight in the Nave",
            "caption": "Branch 2 (b2_03 / e2b) — Beeswax tapers reflecting in quiet wonder before the Nativity.",
        },
        {
            "id": "cg_04_star_and_hearth", "short": "cg_04",
            "title": "IV. Beneath the Star & Hearth",
            "caption": "True Ending (e2c) — Christmas dawn by the embers under a clear winter star.",
        },
    ]

    def _ensure_sets():
        if not isinstance(persistent.endings_seen, set):
            persistent.endings_seen = set(persistent.endings_seen or [])
        if not isinstance(persistent.unlocked_endings, set):
            persistent.unlocked_endings = set(persistent.unlocked_endings or [])
        merged = persistent.endings_seen | persistent.unlocked_endings
        persistent.endings_seen = set(merged)
        persistent.unlocked_endings = set(merged)
        if not isinstance(persistent.unlocked_cgs, set):
            persistent.unlocked_cgs = set(persistent.unlocked_cgs or [])
        if not isinstance(persistent.notified_endings, set):
            persistent.notified_endings = set(persistent.notified_endings or [])

    def ending_count():
        _ensure_sets()
        return len(persistent.endings_seen)

    def cg_count():
        _ensure_sets()
        return len(persistent.unlocked_cgs)

    def unlock_ending(eid):
        _ensure_sets()
        is_new = eid not in persistent.notified_endings
        persistent.endings_seen.add(eid)
        persistent.unlocked_endings.add(eid)
        persistent.notified_endings.add(eid)
        renpy.save_persistent()
        if is_new:
            renpy.play(audio.sfx_ending_unlock, channel="sound")
            meta = next((e for e in ENDINGS_CATALOG if e["id"] == eid), None)
            label = meta["title"] if meta else eid
            renpy.notify("Ending Unlocked ({}/9): {}".format(len(persistent.endings_seen), label))

    def unlock_cg(cid):
        _ensure_sets()
        # Accept either full ID (cg_01_first_snow) or short ID (cg_01)
        norm = cid
        for item in CGS_CATALOG:
            if cid in (item["id"], item["short"]):
                norm = item["id"]
                break
        is_new = norm not in persistent.unlocked_cgs
        persistent.unlocked_cgs.add(norm)
        renpy.save_persistent()
        if is_new:
            renpy.notify("CG Unlocked ({}/4)".format(len(persistent.unlocked_cgs)))

## ============================================================
## 3x3 Ending Gallery Screen
## ============================================================
screen ending_gallery():
    tag menu
    use game_menu(_("Endings ({}/9)").format(ending_count()), scroll=None):
        vbox:
            spacing 16
            xalign 0.5
            yalign 0.5

            if ending_count() >= 9:
                frame:
                    background Frame(Solid("#1e2436f0"), 2, 2)
                    padding (18, 10)
                    xfill True
                    hbox:
                        spacing 16
                        yalign 0.5
                        text "🌾 ★  All 9/9 Endings Unlocked — Wisewolf's Winter Complete!":
                            color gui.hover_color
                            font gui.interface_bold_font
                            size 19
                            yalign 0.5
                        textbutton _("Holo's 9/9 Note"):
                            action Start("ending_complete_quip")
                            text_size 18
                            text_color gui.selected_color
                            text_hover_color gui.hover_color

            grid 3 3:
                spacing 20
                xalign 0.5
                for item in ENDINGS_CATALOG:
                    $ unlocked = item["id"] in persistent.endings_seen
                    frame:
                        xsize 296
                        ysize 144
                        padding (14, 10)
                        if unlocked:
                            background Solid(gui.card_unlocked_bg)
                        else:
                            background Solid(gui.card_bg)
                        vbox:
                            spacing 4
                            xfill True
                            hbox:
                                xfill True
                                text "[item['code']]  [item['icon'] if unlocked else '◇']":
                                    font gui.mono_font
                                    size 15
                                    color (gui.hover_color if unlocked else "#7a8294")
                                text (item["tier"] if unlocked else "Locked"):
                                    font gui.interface_text_font
                                    size 13
                                    color (gui.holo_name_color if unlocked else "#697182")
                                    xalign 1.0
                            if unlocked:
                                text item["title"]:
                                    font gui.text_font
                                    size 19
                                    color gui.text_color
                                text item["quote"]:
                                    font gui.interface_text_font
                                    size 13
                                    color gui.narration_color
                                    line_spacing 1
                                textbutton _("Replay Epilogue ▸"):
                                    action Start(item["replay"])
                                    xalign 1.0
                                    text_size 14
                                    text_color gui.accent_color
                                    text_hover_color gui.hover_color
                            else:
                                text "???":
                                    font gui.text_font
                                    size 19
                                    color "#777f90"
                                text item["hint"]:
                                    font gui.interface_text_font
                                    size 13
                                    color "#8b93a4"
                                    line_spacing 1

## ============================================================
## 2x2 CG Gallery Screen & Full-Screen Touch-Friendly Lightbox
## ============================================================
screen cg_gallery():
    tag menu
    use game_menu(_("CG Gallery ({}/4)").format(cg_count()), scroll=None):
        vbox:
            spacing 16
            xalign 0.5
            yalign 0.5

            grid 2 2:
                spacing 28
                xalign 0.5
                for idx, item in enumerate(CGS_CATALOG):
                    $ unlocked = item["id"] in persistent.unlocked_cgs
                    button:
                        xsize 430
                        ysize 242
                        padding (0, 0)
                        background Solid(gui.card_bg)
                        hover_background Solid("#232a3ef5")
                        if unlocked:
                            action Show("cg_lightbox", index=idx)
                        else:
                            action NullAction()
                        fixed:
                            xfill True
                            yfill True
                            if unlocked:
                                add Transform(item["id"], xsize=430, ysize=242)
                                frame:
                                    yalign 1.0
                                    xfill True
                                    background Solid("#0e111ad8")
                                    padding (12, 8)
                                    text item["title"]:
                                        font gui.interface_bold_font
                                        size 16
                                        color gui.text_color
                            else:
                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    spacing 8
                                    text "❄":
                                        xalign 0.5
                                        size 34
                                        color "#6f788c"
                                    text item["title"]:
                                        xalign 0.5
                                        font gui.text_font
                                        size 19
                                        color "#8f98ab"
                                    text _("Locked — Discover in story"):
                                        xalign 0.5
                                        font gui.interface_text_font
                                        size 15
                                        color "#6e778a"

screen cg_lightbox(index=0):
    modal True
    zorder 200
    default show_caption = True
    $ item = CGS_CATALOG[index]
    $ unlocked_indices = [i for i, c in enumerate(CGS_CATALOG) if c["id"] in persistent.unlocked_cgs]

    key "game_menu" action Hide("cg_lightbox")
    key "K_ESCAPE" action Hide("cg_lightbox")
    key "h" action ToggleScreenVariable("show_caption")

    add Solid("#05070cf5")
    add item["id"]:
        xalign 0.5
        yalign 0.5

    # Large 56x56 touch-friendly Close button (ART_DIRECTION.md §4.1)
    textbutton "×":
        action Hide("cg_lightbox")
        xpos 1204
        ypos 20
        xsize 56
        ysize 56
        background Solid("#0e111ae0")
        hover_background Solid("#2b3446f0")
        text_size 34
        text_color gui.text_color
        text_hover_color gui.hover_color
        text_xalign 0.5
        text_yalign 0.5

    if len(unlocked_indices) > 1:
        $ cur_pos = unlocked_indices.index(index) if index in unlocked_indices else 0
        $ prev_idx = unlocked_indices[(cur_pos - 1) % len(unlocked_indices)]
        $ next_idx = unlocked_indices[(cur_pos + 1) % len(unlocked_indices)]
        textbutton "‹":
            action Show("cg_lightbox", index=prev_idx)
            xpos 20
            yalign 0.5
            xsize 56
            ysize 72
            background Solid("#0e111ad0")
            hover_background Solid("#2b3446f0")
            text_size 38
            text_color gui.text_color
            text_xalign 0.5
            text_yalign 0.5
        textbutton "›":
            action Show("cg_lightbox", index=next_idx)
            xpos 1204
            yalign 0.5
            xsize 56
            ysize 72
            background Solid("#0e111ad0")
            hover_background Solid("#2b3446f0")
            text_size 38
            text_color gui.text_color
            text_xalign 0.5
            text_yalign 0.5

    if show_caption:
        frame:
            yalign 1.0
            yoffset -18
            xalign 0.5
            xsize 980
            background Solid("#0e111ae0")
            padding (22, 12)
            hbox:
                xfill True
                spacing 16
                vbox:
                    spacing 4
                    text item["title"]:
                        font gui.text_font
                        size 22
                        color gui.hover_color
                    text item["caption"]:
                        font gui.interface_text_font
                        size 16
                        color gui.narration_color
                textbutton _("Hide UI"):
                    action ToggleScreenVariable("show_caption")
                    yalign 0.5
                    xalign 1.0
                    text_size 15
                    text_color gui.accent_color
    else:
        textbutton _("Show Caption"):
            action ToggleScreenVariable("show_caption")
            xalign 0.5
            yalign 1.0
            yoffset -16
            background Solid("#0e111ab0")
            padding (16, 8)
            text_size 15
            text_color gui.accent_color
