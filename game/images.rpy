## Holo Christmas VN — Real Phase 2 ASCII Asset & Patch Definitions
## Coordinates from assets/sprites/manifest.json:
##   Base sprites:    584x760 WebP
##   patch_blink:     (180, 239) 230x97
##   patch_talk_half: (249, 325) 104x73
##   patch_talk_open: (249, 325) 104x73

init -1 python:
    _holo_is_speaking = False

    def _holo_speak_cb(event, interact=True, **kwargs):
        global _holo_is_speaking
        if not interact:
            return
        if event == "show":
            _holo_is_speaking = True
        elif event in ("slow_done", "end"):
            _holo_is_speaking = False

## Natural blink ATL overlay (exact manifest patch_blink.webp at 180, 239)
image _holo_blink_overlay:
    Null(230, 97)
    pause 3.4
    "images/sprites/patch_blink.webp"
    pause 0.12
    Null(230, 97)
    pause 4.6
    "images/sprites/patch_blink.webp"
    pause 0.11
    Null(230, 97)
    pause 0.14
    "images/sprites/patch_blink.webp"
    pause 0.10
    repeat

## Subtle talking mouth ATL overlay (exact manifest patch_talk_half/open.webp at 249, 325)
image _holo_talk_anim:
    "images/sprites/patch_talk_half.webp"
    pause 0.11
    "images/sprites/patch_talk_open.webp"
    pause 0.14
    "images/sprites/patch_talk_half.webp"
    pause 0.10
    Null(104, 73)
    pause 0.09
    repeat

image _holo_talk_overlay = ConditionSwitch(
    "_holo_is_speaking", "_holo_talk_anim",
    "True", Null(104, 73),
)

init -1 python:
    def _holo_sprite(base_name):
        base_path = "images/sprites/" + base_name + ".webp"
        return Composite(
            (584, 760),
            (0, 0), base_path,
            (180, 239), "_holo_blink_overlay",
            (249, 325), "_holo_talk_overlay",
        )

## Stage transforms (ART_DIRECTION.md §1.1)
transform stage_holo:
    xcenter 640
    yalign 1.0
    yoffset 18

transform stage_holo_title:
    xcenter 960
    yalign 1.0
    yoffset 24
    alpha 0.96

transform ctc_pulse:
    alpha 0.35
    easein 0.55 alpha 1.0
    easeout 0.55 alpha 0.35
    repeat

## Global Mood Vignette + Center Stage Scrim
image vignette_scrim = "gui/vignette.png"
image ctc_flake_anim:
    "gui/ctc_flake.png"
    ctc_pulse

## ============================================================
## Real Traced-ASCII Backgrounds (4 BGs + aliases, zero placeholders)
## ============================================================
image bg_snow_street = "images/bgs/bg_snow_street.webp"
image bg_hearth_room = "images/bgs/bg_hearth_room.webp"
image bg_market_inn = "images/bgs/bg_market_inn.webp"
image bg_chapel_midnight = "images/bgs/bg_chapel_midnight.webp"
image bg_snowy_overlook = "bg_snow_street"

image bg snow_street = "bg_snow_street"
image bg hearth_room = "bg_hearth_room"
image bg market_inn = "bg_market_inn"
image bg chapel_midnight = "bg_chapel_midnight"
image bg snowy_overlook = "bg_snow_street"

image bg_town_street_night = "bg_snow_street"
image bg_tavern_hearth = "bg_hearth_room"
image bg_chapel_interior = "bg_chapel_midnight"

## ============================================================
## Real Full-Screen ASCII Event CGs (4 CGs + aliases)
## ============================================================
image cg_01_first_snow = "images/cgs/cg_01_first_snow.webp"
image cg_02_apple_toast = "images/cgs/cg_02_apple_toast.webp"
image cg_03_candlelight_nave = "images/cgs/cg_03_candlelight_nave.webp"
image cg_04_star_and_hearth = "images/cgs/cg_04_star_and_hearth.webp"

image cg_01 = "cg_01_first_snow"
image cg_02 = "cg_02_apple_toast"
image cg_03 = "cg_03_candlelight_nave"
image cg_04 = "cg_04_star_and_hearth"

image cg_01_hearth_cider = "cg_01_first_snow"
image cg_02_snowy_walk = "cg_02_apple_toast"
image cg_03_candlelit_manger = "cg_03_candlelight_nave"
image cg_04_waifu_starlight = "cg_04_star_and_hearth"

## ============================================================
## Real Holo ASCII Sprites (14 WebPs + blink/talk box-edit patches)
## ============================================================
image holo coat neutral = _holo_sprite("holo_coat_neutral")
image holo coat smug = _holo_sprite("holo_coat_smug")
image holo coat tease = _holo_sprite("holo_coat_tease")
image holo coat annoyed = _holo_sprite("holo_coat_annoyed")
image holo coat wistful = _holo_sprite("holo_coat_wistful")
image holo coat soft = _holo_sprite("holo_coat_soft")
image holo coat blush = _holo_sprite("holo_coat_blush")
image holo coat laugh = "holo coat tease"

image holo hearth neutral = _holo_sprite("holo_hearth_neutral")
image holo hearth smug = _holo_sprite("holo_hearth_smug")
image holo hearth tease = _holo_sprite("holo_hearth_tease")
image holo hearth annoyed = _holo_sprite("holo_hearth_annoyed")
image holo hearth wistful = _holo_sprite("holo_hearth_wistful")
image holo hearth soft = _holo_sprite("holo_hearth_soft")
image holo hearth blush = _holo_sprite("holo_hearth_blush")
image holo hearth laugh = "holo hearth tease"

## ART_DIRECTION.md §2.1 convenience aliases
image holo pose_neutral smug = "holo coat smug"
image holo pose_neutral playful = "holo coat tease"
image holo pose_neutral deadpan = "holo coat neutral"
image holo pose_neutral pout = "holo coat annoyed"
image holo pose_neutral flustered = "holo coat blush"
image holo pose_neutral melancholy = "holo coat wistful"
image holo pose_neutral reverent = "holo coat soft"
image holo pose_neutral warm_smile = "holo hearth soft"

image holo pose_smug smug = "holo coat smug"
image holo pose_smug playful = "holo coat tease"
image holo pose_smug deadpan = "holo coat neutral"
image holo pose_smug pout = "holo coat annoyed"

image holo pose_bashful flustered = "holo hearth blush"
image holo pose_bashful melancholy = "holo hearth wistful"
image holo pose_bashful reverent = "holo hearth soft"
image holo pose_bashful warm_smile = "holo hearth soft"
