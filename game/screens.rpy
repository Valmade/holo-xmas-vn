## Holo Christmas VN — Authentic 2000s/2010s ADV + NVL HUD & Menus
## Matches ART_DIRECTION.md §1 & §4 (Desktop + renpy.variant("small") Mobile Touch)

init offset = -1

################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    background None
    padding (4, 4)
    activate_sound audio.sfx_ui_click

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    font gui.text_font
    size gui.label_text_size
    color gui.hover_color

style prompt_text is gui_text:
    size gui.interface_text_size
    color gui.text_color

style bar:
    ysize gui.bar_size
    left_bar Solid("#c8a25a")
    right_bar Solid("#262d3f")

style slider:
    ysize gui.slider_size
    left_bar Solid("#c8a25a")
    right_bar Solid("#262d3f")
    thumb Solid("#f2ece1")
    thumb_offset 4

style scrollbar:
    ysize 14
    base_bar Solid("#1b2130")
    thumb Solid("#c8a25a")

style vscrollbar:
    xsize 14
    base_bar Solid("#1b2130")
    thumb Solid("#c8a25a")

style frame:
    padding (16, 12)
    background Solid(gui.panel_bg)

################################################################################
## ADV Say Screen (2000s/2010s Classic Double-Border Box + Floating Nameplate)
################################################################################

screen say(who, what):
    style_prefix "say"

    # Outer brass bevel border + inner midnight slate textbox
    frame:
        id "window"
        xpos gui.textbox_x
        ypos gui.textbox_y
        xsize gui.textbox_width
        ysize gui.textbox_height
        padding (2, 2)
        background Solid("#c8a25ab3")

        frame:
            xfill True
            yfill True
            padding (1, 1)
            background Solid("#f2ece12e")

            frame:
                xfill True
                yfill True
                padding (gui.dialogue_xpos, gui.dialogue_ypos, gui.dialogue_xpos, 18)
                background Solid(gui.panel_bg)

                text what id "what":
                    font gui.text_font
                    size gui.text_size
                    color gui.text_color
                    line_spacing 8
                    outlines [ (1, "#000000cc", 1, 2) ]
                    xmaximum gui.dialogue_width

                # Pulsing snowflake CTC glyph in bottom-right corner
                add "ctc_flake_anim":
                    xalign 1.0
                    yalign 1.0
                    xoffset 12
                    yoffset 4

    # Floating speaker nameplate docked top-left of ADV box
    if who is not None:
        frame:
            id "namebox"
            xpos gui.namebox_x
            ypos gui.namebox_y
            padding (2, 2)
            background Solid("#c8a25ad9")

            frame:
                padding (20, 6)
                background Solid(gui.nameplate_bg)
                text who id "who":
                    font gui.name_text_font
                    size gui.name_text_size
                    outlines [ (1, "#000000cc", 1, 1) ]

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

    use quick_menu

init python:
    config.character_id_prefixes.append('namebox')

################################################################################
## NVL Screen (Full-Screen Translucent Wash + Ornamental Brass Rules)
################################################################################

screen nvl(dialogue, items=None):
    window:
        style "nvl_window"
        background Solid(gui.nvl_wash_bg)
        xfill True
        yfill True

        vbox:
            xalign 0.5
            ypos 66
            xsize gui.nvl_width
            spacing 14

            # Top ornamental brass rule
            hbox:
                xfill True
                spacing 12
                add Solid("#c8a25a66", xsize=370, ysize=1) yalign 0.5
                text "✦" size 16 color "#c8a25a99" yalign 0.5
                add Solid("#c8a25a66", xsize=370, ysize=1) yalign 0.5

            viewport:
                xsize gui.nvl_width
                ysize 500
                mousewheel True
                draggable True
                yinitial 1.0
                vbox:
                    spacing gui.nvl_spacing
                    xfill True
                    use nvl_dialogue(dialogue)

            if items:
                vbox:
                    spacing gui.choice_spacing
                    xalign 0.5
                    for i in items:
                        textbutton i.caption:
                            action i.action
                            style "nvl_button"

            # Bottom ornamental brass rule
            hbox:
                xfill True
                spacing 12
                add Solid("#c8a25a66", xsize=370, ysize=1) yalign 0.5
                text "✦" size 16 color "#c8a25a99" yalign 0.5
                add Solid("#c8a25a66", xsize=370, ysize=1) yalign 0.5

    add "ctc_flake_anim":
        xpos 1050
        ypos 618

    use quick_menu

screen nvl_dialogue(dialogue):
    for d in dialogue:
        window:
            id d.window_id
            background None
            xfill True
            vbox:
                spacing 4
                if d.who is not None:
                    text d.who:
                        id d.who_id
                        font gui.name_text_font
                        size gui.name_text_size
                        color gui.holo_name_color
                text d.what:
                    id d.what_id
                    font gui.text_font
                    size gui.nvl_text_size
                    color gui.text_color
                    line_spacing 8
                    outlines [ (1, "#000000cc", 1, 2) ]

define config.nvl_list_length = 6

style nvl_window is default
style nvl_button is choice_button
style nvl_button_text is choice_button_text

################################################################################
## Choice Menu (Centered Classic Bars, Touch-Scaled on small Variant)
################################################################################

screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.44
        spacing gui.choice_spacing

        for i in items:
            button:
                action i.action
                xsize gui.choice_button_width
                yminimum gui.choice_button_height
                padding (2, 2)
                background Solid("#c8a25aa8")
                hover_background Solid("#e8c476f0")
                activate_sound audio.sfx_choice_select

                frame:
                    xfill True
                    yminimum (gui.choice_button_height - 4)
                    padding (28, 12)
                    background Solid("#0e111ae6")
                    hover_background Solid("#1c2233f5")

                    text i.caption:
                        font gui.text_font
                        size gui.choice_button_text_size
                        color gui.text_color
                        hover_color gui.hover_color
                        xalign 0.5
                        yalign 0.5
                        text_align 0.5

################################################################################
## Quick Menu (Desktop 8-Button Strip vs Mobile 5-Button Touch Strip)
################################################################################

screen quick_menu():
    zorder 100

    if quick_menu:
        if renpy.variant("small"):
            # Safe bottom touch bar so thumb taps don't accidentally advance dialogue
            frame:
                xfill True
                ysize 54
                yalign 1.0
                background Solid("#0a0d14e6")
                padding (16, 3)
                hbox:
                    xalign 0.5
                    yalign 0.5
                    spacing gui.quick_spacing
                    textbutton _("Back") action Rollback() style "quick_touch_button"
                    textbutton _("History") action ShowMenu('history') style "quick_touch_button"
                    textbutton _("Auto") action Preference("auto-forward", "toggle") style "quick_touch_button"
                    textbutton _("Save") action ShowMenu('save') style "quick_touch_button"
                    textbutton _("Menu") action ShowMenu('preferences') style "quick_touch_button"
        else:
            hbox:
                style_prefix "quick"
                xalign 0.5
                ypos 686
                spacing gui.quick_spacing

                textbutton _("Back") action Rollback()
                textbutton _("History") action ShowMenu('history')
                textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
                textbutton _("Auto") action Preference("auto-forward", "toggle")
                textbutton _("Save") action ShowMenu('save')
                textbutton _("Q.Save") action QuickSave()
                textbutton _("Q.Load") action QuickLoad()
                textbutton _("Prefs") action ShowMenu('preferences')

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default:
    padding (8, 3)
    background None
    hover_background Solid("#1e2436c0")

style quick_button_text is gui_text:
    size gui.quick_button_text_size
    font gui.interface_text_font
    idle_color gui.idle_small_color
    hover_color gui.hover_color
    selected_idle_color gui.accent_color

style quick_touch_button is default:
    yminimum 48
    xminimum 150
    padding (18, 8)
    background Solid("#161b29e0")
    hover_background Solid("#283148f0")

style quick_touch_button_text is gui_text:
    size gui.quick_button_text_size
    font gui.interface_bold_font
    color gui.text_color
    hover_color gui.hover_color
    selected_color gui.accent_color
    xalign 0.5
    yalign 0.5

################################################################################
## Main Menu (Title Screen with Snowfall, Holo Right-Third & 0/9 Counter)
################################################################################

screen main_menu():
    tag menu

    add "bg_snow_street"
    add "vignette_scrim"
    add "snow_light"
    add "holo coat neutral" at stage_holo_title

    # Subtle left-side scrim for crisp title/menu legibility
    add Solid("#090b12b8", xsize=540, ysize=720)

    vbox:
        xpos 76
        ypos 84
        spacing 10

        text _("HOLIDAY FAN VISUAL NOVEL"):
            font gui.interface_bold_font
            size 15
            color gui.accent_color
            kerning 2.5

        text _("Wisewolf's\nWinter Hearth"):
            font gui.text_font
            size 54
            color gui.text_color
            line_spacing 4
            outlines [ (2, "#000000cc", 1, 2) ]

        text _("A Christmas Eve Story with Holo"):
            font gui.text_font
            italic True
            size 22
            color gui.narration_color

        if ending_count() >= 9:
            frame:
                background Solid("#1d2335e8")
                padding (12, 6)
                text "🌾 ★  9/9 Complete":
                    font gui.interface_bold_font
                    size 15
                    color gui.hover_color

    vbox:
        xpos 76
        ypos 340
        spacing (14 if renpy.variant("small") else 10)

        textbutton _("Start New Winter") action Start() style "title_nav_button"
        textbutton _("Load Game") action ShowMenu("load") style "title_nav_button"
        textbutton _("CG Gallery ({}/4)").format(cg_count()) action ShowMenu("cg_gallery") style "title_nav_button"
        textbutton _("Endings ({}/9)").format(ending_count()) action ShowMenu("ending_gallery") style "title_nav_button"
        textbutton _("Preferences") action ShowMenu("preferences") style "title_nav_button"
        textbutton _("About") action ShowMenu("about") style "title_nav_button"
        if renpy.variant("pc"):
            textbutton _("Quit") action Quit(confirm=not main_menu) style "title_nav_button"

    text "v[config.version]":
        xpos 76
        ypos 678
        font gui.mono_font
        size 13
        color "#6b7385"

style title_nav_button is default:
    xminimum 310
    yminimum (50 if renpy.variant("small") else 38)
    padding (16, 6)
    background Solid("#121622b0")
    hover_background Solid("#22293ee0")

style title_nav_button_text is gui_text:
    font gui.text_font
    size (26 if renpy.variant("small") else 23)
    color gui.text_color
    hover_color gui.hover_color
    yalign 0.5

################################################################################
## Game Menu Shell & Navigation
################################################################################

screen navigation():
    vbox:
        xpos 44
        ypos 112
        spacing (14 if renpy.variant("small") else 10)

        if main_menu:
            textbutton _("Start") action Start() style "nav_button"
        else:
            textbutton _("History") action ShowMenu("history") style "nav_button"
            textbutton _("Save") action ShowMenu("save") style "nav_button"

        textbutton _("Load") action ShowMenu("load") style "nav_button"
        textbutton _("CG Gallery ({}/4)").format(cg_count()) action ShowMenu("cg_gallery") style "nav_button"
        textbutton _("Endings ({}/9)").format(ending_count()) action ShowMenu("ending_gallery") style "nav_button"
        textbutton _("Preferences") action ShowMenu("preferences") style "nav_button"
        textbutton _("About") action ShowMenu("about") style "nav_button"

        if not main_menu:
            textbutton _("Main Menu") action MainMenu() style "nav_button"

        if renpy.variant("pc"):
            textbutton _("Quit") action Quit(confirm=not main_menu) style "nav_button"

style nav_button is default:
    xminimum 220
    yminimum (48 if renpy.variant("small") else 36)
    padding (14, 6)
    background None
    hover_background Solid("#1d2436d0")

style nav_button_text is gui_text:
    font gui.interface_bold_font
    size (22 if renpy.variant("small") else 19)
    idle_color gui.idle_small_color
    hover_color gui.hover_color
    selected_color gui.accent_color
    yalign 0.5

screen game_menu(title, scroll=None, yinitial=0.0):
    style_prefix "game_menu"

    if main_menu:
        add "bg_snow_street"
    else:
        add "bg_hearth_room"

    add Solid("#090b12e0")
    add Solid("#0e111af0", xsize=286, ysize=720)
    add Solid("#c8a25a66", xsize=1, ysize=720) xpos 286

    use navigation

    # Header bar
    text title:
        xpos 326
        ypos 36
        font gui.text_font
        size 34
        color gui.hover_color

    add Solid("#c8a25a55") xpos 326 ypos 84 xsize 914 ysize 1

    frame:
        xpos 326
        ypos 100
        xsize 914
        ysize 544
        background None
        padding (0, 0)

        if scroll == "viewport":
            viewport:
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True
                xfill True
                yfill True
                vbox:
                    xfill True
                    transclude
        else:
            transclude

    textbutton _("← Return"):
        action Return()
        xpos 44
        ypos 646
        xminimum 210
        yminimum 48
        background Solid("#181d2de0")
        hover_background Solid("#2a3248f0")
        text_font gui.interface_bold_font
        text_size 20
        text_color gui.text_color
        text_hover_color gui.hover_color
        text_xalign 0.5
        text_yalign 0.5

################################################################################
## Save & Load Screens
################################################################################

screen save():
    tag menu
    use file_slots(_("Save Game"))

screen load():
    tag menu
    use file_slots(_("Load Game"))

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):
        vbox:
            spacing 16
            xfill True

            grid gui.file_slot_cols gui.file_slot_rows:
                spacing 18
                xalign 0.5

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1
                    button:
                        action FileAction(slot)
                        xsize gui.slot_button_width
                        ysize gui.slot_button_height
                        padding (10, 10)
                        background Solid(gui.card_bg)
                        hover_background Solid("#22293ef0")
                        vbox:
                            spacing 6
                            xfill True
                            add FileScreenshot(slot) xalign 0.5
                            text FileTime(slot, format=_("{#file_time}%b %d, %H:%M"), empty=_("Empty Slot")):
                                font gui.interface_text_font
                                size 15
                                color gui.text_color
                                xalign 0.5
                            text FileSaveName(slot):
                                font gui.interface_text_font
                                size 13
                                color gui.narration_color
                                xalign 0.5

            hbox:
                xalign 0.5
                spacing 12
                textbutton _("<") action FilePagePrevious() style "page_btn"
                if config.has_autosave:
                    textbutton _("Auto") action FilePage("auto") style "page_btn"
                if config.has_quicksave:
                    textbutton _("Quick") action FilePage("quick") style "page_btn"
                for page in range(1, 6):
                    textbutton "[page]" action FilePage(page) style "page_btn"
                textbutton _(">") action FilePageNext() style "page_btn"

style page_btn is default:
    yminimum 40
    xminimum 44
    padding (12, 6)
    background Solid("#151a27e0")
    hover_background Solid("#262f46f0")

style page_btn_text is gui_text:
    size 17
    color gui.idle_small_color
    hover_color gui.hover_color
    selected_color gui.accent_color
    xalign 0.5
    yalign 0.5

################################################################################
## Preferences Screen
################################################################################

screen preferences():
    tag menu
    use game_menu(_("Preferences"), scroll="viewport"):
        vbox:
            spacing 24

            hbox:
                spacing 48
                if renpy.variant("pc") or renpy.variant("web"):
                    vbox:
                        spacing 8
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window") style "pref_btn"
                        textbutton _("Fullscreen") action Preference("display", "fullscreen") style "pref_btn"

                vbox:
                    spacing 8
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle") style "pref_btn"
                    textbutton _("After Choices") action Preference("after choices", "toggle") style "pref_btn"
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle")) style "pref_btn"

            hbox:
                spacing 48
                vbox:
                    spacing 10
                    xsize 380
                    label _("Text Speed")
                    bar value Preference("text speed")
                    label _("Auto-Forward Time")
                    bar value Preference("auto-forward time")

                vbox:
                    spacing 10
                    xsize 380
                    label _("Music Volume")
                    bar value Preference("music volume")
                    label _("Sound & Ambience Volume")
                    bar value Preference("sound volume")
                    textbutton _("Mute All") action Preference("all mute", "toggle") style "pref_btn"

style pref_btn is default:
    yminimum 38
    padding (12, 5)
    background Solid("#151a27d0")
    hover_background Solid("#262f46f0")

style pref_btn_text is gui_text:
    size 18
    color gui.idle_small_color
    hover_color gui.hover_color
    selected_color gui.hover_color

################################################################################
## History Screen
################################################################################

screen history():
    tag menu
    predict False

    use game_menu(_("Dialogue History"), scroll="viewport", yinitial=1.0):
        vbox:
            spacing 16
            xfill True
            for h in _history_list:
                frame:
                    background Solid("#121622b8")
                    padding (16, 10)
                    xfill True
                    vbox:
                        spacing 4
                        if h.who:
                            text h.who:
                                font gui.name_text_font
                                size 20
                                color (h.who_args.get("color", gui.holo_name_color) if hasattr(h, "who_args") else gui.holo_name_color)
                        $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                        text what:
                            font gui.text_font
                            size 22
                            color gui.text_color
                            line_spacing 4

            if not _history_list:
                text _("The dialogue history is empty."):
                    font gui.text_font
                    italic True
                    size 22
                    color gui.narration_color

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art", "i", "b" }

################################################################################
## About, Confirm, Skip & Notify Screens
################################################################################

screen about():
    tag menu
    use game_menu(_("About"), scroll="viewport"):
        vbox:
            spacing 16
            label "[config.name!t]"
            text _("Version [config.version!t]") font gui.mono_font size 16 color gui.accent_color
            if gui.about:
                text "[gui.about!t]" font gui.text_font size 22 color gui.text_color line_spacing 6
            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]."):
                font gui.interface_text_font
                size 17
                color gui.narration_color

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#05070cc8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 560
        padding (2, 2)
        background Solid("#c8a25ad9")

        frame:
            xfill True
            padding (32, 28)
            background Solid("#0e111af5")
            vbox:
                spacing 28
                xalign 0.5
                text _(message):
                    font gui.text_font
                    size 24
                    color gui.text_color
                    xalign 0.5
                    text_align 0.5
                hbox:
                    xalign 0.5
                    spacing 40
                    textbutton _("Yes") action yes_action style "confirm_btn"
                    textbutton _("No") action no_action style "confirm_btn"

    key "game_menu" action no_action

style confirm_btn is default:
    xminimum 130
    yminimum 48
    background Solid("#1a2033f0")
    hover_background Solid("#2d3754f5")

style confirm_btn_text is gui_text:
    font gui.interface_bold_font
    size 20
    color gui.text_color
    hover_color gui.hover_color
    xalign 0.5
    yalign 0.5

screen skip_indicator():
    zorder 100
    frame:
        xpos 24
        ypos 20
        background Solid("#0e111ad8")
        padding (16, 8)
        text _("Skipping ▸▸") font gui.interface_bold_font size 17 color gui.hover_color

screen notify(message):
    zorder 150
    frame:
        xpos 24
        ypos 20
        background Solid("#0e111ae8")
        padding (18, 10)
        text "[message!tq]" font gui.interface_bold_font size gui.notify_text_size color gui.hover_color
    timer 3.25 action Hide('notify')
