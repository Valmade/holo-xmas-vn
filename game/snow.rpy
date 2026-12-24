## Holo Christmas VN — Lightweight Multi-Layer Winter Snowfall
## Mobile-safe: caps total particles <= 32 on renpy.variant("small") per ART_DIRECTION.md §4.2.

init python:
    def _make_snow_layer(light=True):
        small = renpy.variant("small")
        if small:
            c_far, c_mid, c_near = (12, 8, 5) if light else (14, 10, 8)
        else:
            c_far, c_mid, c_near = (26, 16, 8) if light else (38, 24, 14)

        far = SnowBlossom("gui/snowflake_sm.png", count=c_far, border=40, xspeed=(-14, 14), yspeed=(28, 48), start=8, fast=True, horizontal=False)
        mid = SnowBlossom("gui/snowflake_md.png", count=c_mid, border=50, xspeed=(-24, 24), yspeed=(46, 76), start=8, fast=True, horizontal=False)
        near = SnowBlossom("gui/snowflake_lg.png", count=c_near, border=60, xspeed=(-34, 34), yspeed=(70, 108), start=8, fast=True, horizontal=False)
        return Fixed(far, mid, near)

image snow_light = _make_snow_layer(light=True)
image snow_heavy = _make_snow_layer(light=False)
