## Holo Christmas VN — Project Options & Web Build Configuration

define config.name = _("Wisewolf's Winter Hearth")
define gui.show_name = True
define config.version = "1.0.2"

define gui.about = _p("""
    A cozy 2000s-era winter visual novel starring Holo the Wisewolf.

    Built with Ren'Py 8 for desktop and mobile browsers (GitHub Pages Web/WASM).
    3×3 branching structure · 9 endings · 4 event CGs · Traced ASCII art.
    """)

define build.name = "HoloChristmasVN"

## Audio channels & defaults
define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.default_music_volume = 0.72
define config.default_sfx_volume = 0.85

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = dissolve
define config.end_game_transition = fade

define config.window = "auto"
define config.window_show_transition = Dissolve(0.2)
define config.window_hide_transition = Dissolve(0.2)

default preferences.text_cps = 48
default preferences.afm_time = 15

define config.save_directory = "HoloChristmasVN-20261224"
define config.window_icon = "gui/window_icon.png"
define config.check_conflicting_properties = True

## Keep Web/WASM game.zip lean: exclude design docs, source proofs, placeholders, tools, and output dirs.
init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**.md', None)
    build.classify('art-proof/**', None)
    build.classify('assets/**', None)
    build.classify('web-build/**', None)
    build.classify('**.zip', None)
    build.classify('release/**', None)
    build.classify('qa/**', None)
    build.classify('tools/**', None)
    build.classify('game/cache/**', None)
    build.classify('game/images/placeholders/**', None)
    build.classify('game/**.rpy', None)
    build.classify('game/**.rpyc', 'all')
    build.classify('game/**.png', 'all')
    build.classify('game/**.webp', 'all')
    build.classify('game/**.jpg', 'all')
    build.classify('game/**.ogg', 'all')
    build.classify('game/**.mp3', 'all')
    build.classify('game/**.ttf', 'all')
    build.classify('game/**.otf', 'all')
    build.classify('game/**.txt', 'all')
