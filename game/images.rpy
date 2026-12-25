## Holo Christmas VN — Real Phase 2 ASCII Asset & Patch Definitions
## 3-slot sprite composite (body + eyes + mouth), all pre-cut transparent RGBA WebPs:
##   Base sprites:    584x760, with the eye box and mouth box cleared to alpha 0
##   eye box:         (180, 239) 230x97  -> <sprite>_eyes.webp (open) / patch_blink.webp (closed)
##   mouth box:       (249, 336) 104x62  -> <sprite>_mouth.webp (idle) / patch_talk_half|open.webp
## The mouth box starts at y=336, exactly where the eye box ends, so the two slots
## never overlap. (The original talk patches sat at y=325 and overlapped the eye box
## by 11 rows; those rows hold no mouth art, so the talk patches are cropped to y=336.)
## Because the slots are cleared in the body, a blink or talk frame REPLACES the
## open eyes / idle mouth instead of being drawn on top of them (no ghosting).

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

    _HOLO_EYE_POS = (180, 239)
    _HOLO_MOUTH_POS = (249, 336)

    def _holo_sprite(base_name):
        """Body with cleared eye/mouth boxes, plus blinking eyes and talking mouth slots."""
        sprite_dir = "images/sprites/"
        eyes_open = sprite_dir + base_name + "_eyes.webp"
        mouth_idle = sprite_dir + base_name + "_mouth.webp"

        # Natural blink cadence: open, then three short closures.
        eyes = Animation(
            eyes_open, 3.4,
            sprite_dir + "patch_blink.webp", 0.12,
            eyes_open, 4.6,
            sprite_dir + "patch_blink.webp", 0.11,
            eyes_open, 0.14,
            sprite_dir + "patch_blink.webp", 0.10,
        )

        # Mouth cycles half / open / half / idle only while Holo's line is typing.
        mouth_talk = Animation(
            sprite_dir + "patch_talk_half.webp", 0.11,
            sprite_dir + "patch_talk_open.webp", 0.14,
            sprite_dir + "patch_talk_half.webp", 0.10,
            mouth_idle, 0.09,
        )
        mouth = ConditionSwitch(
            "_holo_is_speaking", mouth_talk,
            "True", mouth_idle,
        )

        return Composite(
            (584, 760),
            (0, 0), sprite_dir + base_name + ".webp",
            _HOLO_EYE_POS, eyes,
            _HOLO_MOUTH_POS, mouth,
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
