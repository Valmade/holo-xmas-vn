## Holo Christmas VN — GUI Palette, Typography & Mobile Variant Overrides
## Matches ART_DIRECTION.md §1 & §4 (1280x720 virtual resolution)

init offset = -2

init python:
    gui.init(1280, 720)

define gui.language = "unicode"
define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(4, 4, 4, 4)
define gui.button_tile = False
define gui.button_text_font = "fonts/SourceSansPro-Regular.ttf"
define gui.button_text_size = 20
define gui.button_text_idle_color = '#9aa3b2'
define gui.button_text_hover_color = '#e8c476'
define gui.button_text_selected_color = '#f2ece1'
define gui.button_text_insensitive_color = '#555c6b'

## Palette (Midnight Slate + Warm Brass Gold + Parchment Ivory)
define gui.accent_color = '#c8a25a'
define gui.idle_color = '#9aa3b2'
define gui.idle_small_color = '#b2bac8'
define gui.hover_color = '#e8c476'
define gui.selected_color = '#f2ece1'
define gui.insensitive_color = '#555c6b'
define gui.muted_color = '#2b3446'
define gui.hover_muted_color = '#445069'

define gui.text_color = '#f2ece1'
define gui.interface_text_color = '#f2ece1'
define gui.narration_color = '#d9d2c5'
define gui.holo_name_color = '#e89b4c'
define gui.side_name_color = '#9cb2c9'

define gui.panel_bg = '#0e111adc'
define gui.nameplate_bg = '#181c28f0'
define gui.nvl_wash_bg = '#080a11c7'
define gui.card_bg = '#121622e6'
define gui.card_unlocked_bg = '#191f30f0'

## Bundled Open-Source Fonts
define gui.text_font = "fonts/SourceSerifPro-Regular.ttf"
define gui.name_text_font = "fonts/SourceSansPro-Semibold.ttf"
define gui.interface_text_font = "fonts/SourceSansPro-Regular.ttf"
define gui.interface_bold_font = "fonts/SourceSansPro-Semibold.ttf"
define gui.mono_font = "fonts/DejaVuSansMono.ttf"

## Desktop Typography & Layout
define gui.text_size = 28
define gui.name_text_size = 24
define gui.nvl_text_size = 30
define gui.interface_text_size = 20
define gui.label_text_size = 26
define gui.notify_text_size = 18
define gui.title_text_size = 48
define gui.quick_button_text_size = 16

## ADV Textbox (Desktop: 1120x196 at x=80, y=504)
define gui.textbox_width = 1120
define gui.textbox_height = 196
define gui.textbox_x = 80
define gui.textbox_y = 504
define gui.namebox_x = 96
define gui.namebox_y = 472
define gui.dialogue_xpos = 36
define gui.dialogue_ypos = 26
define gui.dialogue_width = 1048

## Choice Menu (Desktop)
define gui.choice_button_width = 840
define gui.choice_button_height = 60
define gui.choice_button_text_size = 24
define gui.choice_spacing = 18

## Quick Menu
define gui.quick_button_min_height = 30
define gui.quick_spacing = 16

## NVL Mode
define gui.nvl_width = 820
define gui.nvl_spacing = 24
define gui.nvl_thought_xpos = 0
define gui.nvl_name_width = 140
define gui.nvl_text_xpos = 160
define gui.nvl_text_width = 660

## Save / Load Slots
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2
define gui.slot_button_width = 276
define gui.slot_button_height = 206
define config.thumbnail_width = 256
define config.thumbnail_height = 144

define gui.history_length = 250
define gui.history_height = None
define gui.bar_size = 22
define gui.slider_size = 22

## Mobile / Touch Overrides (renpy.variant("small") per ART_DIRECTION.md §1 & §4.1)
init python:
    if renpy.variant("small"):
        gui.text_size = 34
        gui.name_text_size = 28
        gui.nvl_text_size = 36
        gui.interface_text_size = 24
        gui.label_text_size = 30
        gui.notify_text_size = 22
        gui.quick_button_text_size = 22

        # Expanded ADV box: 1220x230 at x=30, y=462 (leaving safe bottom margin for touch quick menu)
        gui.textbox_width = 1220
        gui.textbox_height = 210
        gui.textbox_x = 30
        gui.textbox_y = 452
        gui.namebox_x = 46
        gui.namebox_y = 416
        gui.dialogue_xpos = 32
        gui.dialogue_ypos = 22
        gui.dialogue_width = 1156

        # Oversized touch-friendly choice buttons: 980x84 with 24px spacing
        gui.choice_button_width = 980
        gui.choice_button_height = 84
        gui.choice_button_text_size = 28
        gui.choice_spacing = 24

        # Touch-friendly quick menu (>=48px tap targets, 18px gaps)
        gui.quick_button_min_height = 48
        gui.quick_spacing = 18

        gui.file_slot_cols = 2
        gui.file_slot_rows = 2
        gui.slot_button_width = 410
        gui.slot_button_height = 230
        gui.bar_size = 34
        gui.slider_size = 34
