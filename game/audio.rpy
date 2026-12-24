## Holo Christmas VN — Audio Channel Registration & Track Definitions
## Covers all SCRIPT_BIBLE.md §3.3 and ART_DIRECTION.md §3 IDs.

init python:
    renpy.music.register_channel("ambience", mixer="sfx", loop=True, stop_on_mute=True, tight=False)

## BGM (SCRIPT_BIBLE.md primary + ART_DIRECTION.md aliases)
define audio.bgm_hearth = "audio/bgm_hearth.ogg"
define audio.bgm_title_snowfall = "audio/bgm_hearth.ogg"

define audio.bgm_banter = "audio/bgm_banter.ogg"
define audio.bgm_tavern_banter = "audio/bgm_banter.ogg"

define audio.bgm_winter_solitude = "audio/bgm_winter_solitude.ogg"

define audio.bgm_silent_night = "audio/bgm_silent_night.ogg"
define audio.bgm_midnight_mass = "audio/bgm_silent_night.ogg"

define audio.bgm_christmas_morning = "audio/bgm_christmas_morning.ogg"

## Ambience Beds (loopable low-mix)
define audio.amb_hearth_crackle = "audio/amb_hearth_crackle.ogg"
define audio.sfx_fire_crackle = "audio/amb_hearth_crackle.ogg"
define audio.amb_winter_wind = "audio/amb_winter_wind.ogg"
define audio.amb_chapel_quiet = "audio/amb_chapel_quiet.ogg"

## Scene & UI SFX
define audio.sfx_snow_door = "audio/sfx_snow_door.ogg"
define audio.sfx_door_tavern = "audio/sfx_snow_door.ogg"
define audio.sfx_mug_clink = "audio/sfx_mug_clink.ogg"
define audio.sfx_church_bell = "audio/sfx_church_bell.ogg"
define audio.sfx_church_bells = "audio/sfx_church_bell.ogg"
define audio.sfx_snow_steps = "audio/sfx_snow_steps.ogg"
define audio.sfx_tail_poof = "audio/sfx_tail_poof.ogg"

define audio.sfx_ui_hover = "audio/sfx_ui_hover.ogg"
define audio.sfx_ui_click = "audio/sfx_ui_click.ogg"
define audio.sfx_choice_select = "audio/sfx_choice_select.ogg"
define audio.sfx_ending_unlock = "audio/sfx_ending_unlock.ogg"

## Title screen music (unlocked on first tap in mobile browsers by Ren'Py Web)
define config.main_menu_music = audio.bgm_hearth
