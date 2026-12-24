#!/usr/bin/env python3
"""Generate tasteful, palette-matched placeholder PNGs for Holo Christmas VN Phase 3."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

BASE = "/workspace/projects/holo-xmas-vn/game"
PH = os.path.join(BASE, "images", "placeholders")
GUI = os.path.join(BASE, "gui")
FONTS = os.path.join(BASE, "fonts")

os.makedirs(os.path.join(PH, "sprites"), exist_ok=True)
os.makedirs(os.path.join(PH, "bgs"), exist_ok=True)
os.makedirs(os.path.join(PH, "cgs"), exist_ok=True)
os.makedirs(GUI, exist_ok=True)

def load_font(name, size):
    p = os.path.join(FONTS, name)
    if os.path.exists(p):
        return ImageFont.truetype(p, size)
    return ImageFont.load_default()

FONT_SERIF = lambda sz: load_font("SourceSerifPro-Regular.ttf", sz)
FONT_SANS = lambda sz: load_font("SourceSansPro-Semibold.ttf", sz)
FONT_MONO = lambda sz: load_font("DejaVuSansMono.ttf", sz)

def draw_gradient(img, top_rgb, bot_rgb):
    w, h = img.size
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        r = int(top_rgb[0] * (1 - t) + bot_rgb[0] * t)
        g = int(top_rgb[1] * (1 - t) + bot_rgb[1] * t)
        b = int(top_rgb[2] * (1 - t) + bot_rgb[2] * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b))

def draw_ascii_texture(draw, w, h, color, step_x=18, step_y=20, seed=1):
    f = FONT_MONO(12)
    chars = ".:-~=+*#/\\"
    for y in range(10, h - 10, step_y):
        for x in range(10, w - 10, step_x):
            v = (x * 13 + y * 29 + seed * 97) % 37
            if v < len(chars):
                draw.text((x, y), chars[v], fill=color, font=f)

# 1. Backgrounds (1280x720, dim <=45-50% luminance per ART_DIRECTION.md)
BGS = [
    ("bg_snow_street", (11, 16, 30), (22, 31, 50), (75, 88, 110), (140, 106, 54), "Snowy Market Lane — Christmas Eve", "lanterns"),
    ("bg_hearth_room", (18, 13, 10), (38, 24, 16), (77, 56, 40), (138, 81, 36), "Fireside Hearth Room", "hearth"),
    ("bg_market_inn", (22, 15, 11), (44, 28, 18), (92, 66, 44), (168, 114, 52), "Christmas Eve Tavern & Market", "inn"),
    ("bg_chapel_midnight", (12, 15, 24), (24, 22, 30), (62, 50, 41), (154, 125, 74), "Parish Chapel — Midnight Mass", "chapel"),
    ("bg_snowy_overlook", (8, 13, 26), (18, 28, 48), (84, 98, 120), (223, 207, 166), "Snowy Overlook — Starlight", "overlook"),
]

for bid, top_c, bot_c, mid_c, acc_c, label, motif in BGS:
    img = Image.new("RGB", (1280, 720), top_c)
    draw_gradient(img, top_c, bot_c)
    d = ImageDraw.Draw(img, "RGBA")
    draw_ascii_texture(d, 1280, 720, (*mid_c, 42), seed=len(bid))

    if motif == "lanterns":
        # Distant gables & lantern pools
        for gx in [80, 260, 960, 1120]:
            d.polygon([(gx, 460), (gx + 70, 320), (gx + 140, 460)], fill=(18, 24, 38, 210))
            d.rectangle([gx + 12, 460, gx + 128, 660], fill=(16, 22, 34, 210))
            d.rectangle([gx + 52, 500, gx + 88, 548], fill=(*acc_c, 120))
        d.ellipse([190, 240, 310, 360], fill=(*acc_c, 36))
        d.ellipse([990, 220, 1110, 340], fill=(*acc_c, 36))
    elif motif == "hearth":
        # Stone fireplace glow left + frost window right
        d.rectangle([60, 240, 310, 620], fill=(32, 22, 16, 220), outline=(*mid_c, 140), width=2)
        d.ellipse([105, 390, 265, 580], fill=(*acc_c, 95))
        d.ellipse([135, 430, 235, 560], fill=(210, 130, 58, 120))
        d.rectangle([970, 140, 1190, 410], fill=(16, 24, 42, 220), outline=(*mid_c, 160), width=3)
        d.line([(1080, 140), (1080, 410)], fill=(*mid_c, 160), width=3)
        d.line([(970, 275), (1190, 275)], fill=(*mid_c, 160), width=3)
    elif motif == "inn":
        # Hanging lantern beams
        d.line([(0, 140), (1280, 140)], fill=(*mid_c, 160), width=6)
        for lx in [180, 420, 860, 1100]:
            d.line([(lx, 140), (lx, 210)], fill=(*mid_c, 160), width=2)
            d.ellipse([lx - 45, 195, lx + 45, 285], fill=(*acc_c, 48))
            d.rectangle([lx - 12, 210, lx + 12, 246], fill=(*acc_c, 160))
    elif motif == "chapel":
        # Arched stained glass + candle rows
        d.pieslice([520, 70, 760, 310], 180, 360, fill=(28, 36, 58, 180), outline=(*acc_c, 90), width=2)
        d.rectangle([520, 190, 760, 390], fill=(24, 30, 48, 180), outline=(*acc_c, 90), width=2)
        for cx in [140, 220, 300, 980, 1060, 1140]:
            d.ellipse([cx - 28, 410, cx + 28, 466], fill=(*acc_c, 45))
            d.rectangle([cx - 4, 438, cx + 4, 500], fill=(220, 208, 180, 140))
    elif motif == "overlook":
        # Prominent Bethlehem star + distant village lights
        sx, sy = 640, 130
        d.ellipse([sx - 44, sy - 44, sx + 44, sy + 44], fill=(*acc_c, 40))
        d.line([(sx, sy - 34), (sx, sy + 34)], fill=(*acc_c, 220), width=2)
        d.line([(sx - 34, sy), (sx + 34, sy)], fill=(*acc_c, 220), width=2)
        for vx in range(140, 1160, 95):
            vy = 470 + (vx * 7) % 35
            d.ellipse([vx - 8, vy - 8, vx + 8, vy + 8], fill=(200, 150, 75, 110))

    # Subtle bottom-left placeholder tag
    d.text((24, 20), f"[PLACEHOLDER BG: {bid}] {label}", fill=(200, 162, 90, 115), font=FONT_MONO(13))
    img.save(os.path.join(PH, "bgs", f"{bid}.png"), optimize=True)

# 2. CGs (1280x720)
CGS = [
    ("cg_01_first_snow", (16, 20, 34), (48, 28, 20), (232, 155, 76), "CG 01 — First Snow & Spiced Apple", "Holo framed by frost-rimmed glass, holding a warm red spiced apple."),
    ("cg_02_apple_toast", (28, 18, 12), (62, 36, 18), (233, 162, 82), "CG 02 — The Merchant's Apple Toast", "Lantern-lit tavern table, steaming cider mugs raised with a Wisewolf smirk."),
    ("cg_03_candlelight_nave", (14, 16, 26), (44, 34, 22), (218, 186, 116), "CG 03 — Candlelight in the Nave", "Midnight Mass tapers reflecting in amber eyes before the humble Nativity."),
    ("cg_04_star_and_hearth", (10, 16, 30), (36, 26, 34), (240, 214, 156), "CG 04 — Beneath the Star & Hearth", "Christmas dawn by the embers; unguarded warm smile under a clear winter star."),
]

for cid, top_c, bot_c, acc_c, title, desc in CGS:
    img = Image.new("RGB", (1280, 720), top_c)
    draw_gradient(img, top_c, bot_c)
    d = ImageDraw.Draw(img, "RGBA")
    draw_ascii_texture(d, 1280, 720, (*acc_c, 36), step_x=14, step_y=16, seed=len(cid) * 3)
    # Ornamental frame
    d.rectangle([48, 42, 1232, 678], outline=(200, 162, 90, 150), width=2)
    d.rectangle([58, 52, 1222, 668], outline=(242, 236, 225, 50), width=1)
    # Warm center glow
    d.ellipse([420, 130, 860, 570], fill=(*acc_c, 38))
    d.ellipse([510, 210, 770, 470], fill=(*acc_c, 48))
    # Stylized wolf-ears emblem
    d.polygon([(580, 290), (608, 215), (632, 285)], fill=(181, 106, 69, 220), outline=(240, 230, 214, 180))
    d.polygon([(648, 285), (672, 215), (700, 290)], fill=(181, 106, 69, 220), outline=(240, 230, 214, 180))
    d.ellipse([570, 275, 710, 415], fill=(168, 88, 56, 220))
    d.ellipse([590, 295, 690, 395], fill=(242, 216, 196, 235))
    d.ellipse([612, 336, 628, 352], fill=(224, 90, 58, 255))
    d.ellipse([652, 336, 668, 352], fill=(224, 90, 58, 255))
    # Caption plate
    d.rectangle([240, 475, 1040, 610], fill=(14, 17, 26, 215), outline=(200, 162, 90, 190), width=2)
    d.text((640, 512), title, fill=(242, 236, 225, 255), font=FONT_SERIF(30), anchor="mm")
    d.text((640, 558), desc, fill=(217, 210, 197, 230), font=FONT_SANS(18), anchor="mm")
    d.text((640, 590), f"[PLACEHOLDER CG: {cid}]", fill=(200, 162, 90, 180), font=FONT_MONO(13), anchor="mm")
    img.save(os.path.join(PH, "cgs", f"{cid}.png"), optimize=True)

# 3. Holo Sprites (2 poses x 8 expressions = 16 RGBA PNGs, 540x680)
POSES = {
    "coat": ((43, 52, 59), (143, 45, 54), "Winter Cloak"),
    "hearth": ((92, 62, 48), (168, 122, 68), "Fireside Tunic"),
}
EXPRS = {
    "neutral": ("•  •", "—", False, 0),
    "smug": ("¬  ¬", "◡", False, -6),
    "tease": ("^  •", "ω", False, 4),
    "annoyed": ("ˋ  ˊ", "︵", False, -14),
    "wistful": ("·  ·", "﹏", False, -10),
    "soft": ("︶  ︶", "◡", False, 2),
    "blush": ("›  ‹", "ω", True, 6),
    "laugh": ("^  ^", "D", False, 8),
}

for pose, (cloak_c, scarf_c, pose_label) in POSES.items():
    for expr, (eyes_txt, mouth_txt, has_blush, ear_tilt) in EXPRS.items():
        img = Image.new("RGBA", (540, 680), (0, 0, 0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        # Fluffy tail peeking right
        d.ellipse([325, 420, 505, 620], fill=(181, 106, 69, 235))
        d.ellipse([405, 455, 502, 555], fill=(240, 230, 214, 240))
        # Torso / cloak or tunic
        d.polygon([(115, 680), (165, 345), (375, 345), (425, 680)], fill=(*cloak_c, 245), outline=(200, 162, 90, 150))
        # Burgundy scarf / shawl + wheat pouch
        d.rounded_rectangle([185, 330, 355, 395], radius=24, fill=(*scarf_c, 245))
        d.ellipse([246, 395, 294, 450], fill=(217, 167, 74, 235), outline=(140, 107, 72, 255), width=2)
        # Hair back
        d.ellipse([155, 130, 385, 415], fill=(110, 52, 32, 245))
        d.ellipse([168, 120, 372, 365], fill=(168, 88, 56, 250))
        # Wolf ears (tilted subtly by expression)
        d.polygon([(185, 175), (202 + ear_tilt, 72), (248, 155)], fill=(181, 106, 69, 255))
        d.polygon([(198, 162), (208 + ear_tilt, 98), (236, 152)], fill=(240, 230, 214, 235))
        d.polygon([(292, 155), (338 - ear_tilt, 72), (355, 175)], fill=(181, 106, 69, 255))
        d.polygon([(304, 152), (332 - ear_tilt, 98), (342, 162)], fill=(240, 230, 214, 235))
        # Face
        d.ellipse([195, 165, 345, 325], fill=(242, 216, 196, 255))
        # Hair bangs
        d.pieslice([188, 145, 352, 260], 180, 360, fill=(168, 88, 56, 255))
        # Amber eyes
        d.ellipse([224, 232, 250, 256], fill=(224, 90, 58, 255))
        d.ellipse([290, 232, 316, 256], fill=(224, 90, 58, 255))
        d.ellipse([232, 236, 240, 244], fill=(240, 168, 64, 255))
        d.ellipse([298, 236, 306, 244], fill=(240, 168, 64, 255))
        if has_blush:
            d.ellipse([206, 258, 238, 276], fill=(232, 122, 134, 155))
            d.ellipse([302, 258, 334, 276], fill=(232, 122, 134, 155))
        # Expression cue
        d.text((270, 286), mouth_txt, fill=(110, 52, 32, 235), font=FONT_MONO(20), anchor="mm")
        # Clean label pill on lower torso
        d.rounded_rectangle([148, 492, 392, 554], radius=8, fill=(14, 17, 26, 215), outline=(200, 162, 90, 195), width=2)
        d.text((270, 513), f"Holo — {pose} / {expr}", fill=(232, 155, 76, 255), font=FONT_SANS(16), anchor="mm")
        d.text((270, 537), f"[{pose_label} · placeholder]", fill=(217, 210, 197, 200), font=FONT_MONO(12), anchor="mm")
        img.save(os.path.join(PH, "sprites", f"holo_{pose}_{expr}.png"), optimize=True)

# 4. GUI assets: snowflakes, vignette, CTC, window_icon
for name, sz, alpha in [("snowflake_sm.png", 10, 170), ("snowflake_md.png", 16, 210), ("snowflake_lg.png", 22, 235)]:
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    c = sz // 2
    for r in range(c, 0, -1):
        a = int(alpha * (1 - (r - 1) / max(1, c)) ** 0.7)
        d.ellipse([c - r, c - r, c + r, c + r], fill=(242, 246, 255, a))
    im.save(os.path.join(GUI, name), optimize=True)

# CTC 6-point snowflake (18x18)
ctc = Image.new("RGBA", (18, 18), (0, 0, 0, 0))
cd = ImageDraw.Draw(ctc, "RGBA")
for ang in [0, 60, 120]:
    rad = math.radians(ang)
    dx, dy = math.cos(rad) * 7, math.sin(rad) * 7
    cd.line([(9 - dx, 9 - dy), (9 + dx, 9 + dy)], fill=(232, 196, 118, 255), width=2)
cd.ellipse([7, 7, 11, 11], fill=(242, 236, 225, 255))
ctc.save(os.path.join(GUI, "ctc_flake.png"), optimize=True)

# Subtle radial vignette + center stage scrim (1280x720)
vig = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
# Build at 320x180 and upscale smoothly for speed
vsmall = Image.new("RGBA", (320, 180), (0, 0, 0, 0))
px = vsmall.load()
for y in range(180):
    ny = (y - 90) / 90.0
    for x in range(320):
        nx = (x - 160) / 160.0
        dist = math.sqrt(nx * nx + ny * ny)
        edge_a = int(max(0.0, min(1.0, (dist - 0.55) / 0.85)) * 82)
        # Soft center drop-scrim x=380..900 -> 95..225
        scrim = max(0.0, 1.0 - abs(x - 160) / 72.0) * 34 if y > 24 else 0.0
        a = min(110, edge_a + int(scrim))
        px[x, y] = (9, 11, 18, a)
vig = vsmall.resize((1280, 720), Image.Resampling.BILINEAR)
vig.save(os.path.join(GUI, "vignette.png"), optimize=True)

# Window icon (256x256)
ico = Image.new("RGBA", (256, 256), (14, 17, 26, 255))
idraw = ImageDraw.Draw(ico, "RGBA")
idraw.rounded_rectangle([14, 14, 242, 242], radius=28, fill=(24, 28, 40, 255), outline=(200, 162, 90, 255), width=5)
idraw.polygon([(74, 148), (94, 58), (124, 134)], fill=(181, 106, 69, 255))
idraw.polygon([(132, 134), (162, 58), (182, 148)], fill=(181, 106, 69, 255))
idraw.ellipse([76, 118, 180, 212], fill=(232, 155, 76, 255))
idraw.text((128, 168), "★", fill=(14, 17, 26, 255), font=FONT_SANS(54), anchor="mm")
ico.save(os.path.join(GUI, "window_icon.png"), optimize=True)

print("Generated all placeholder sprites (16), BGs (5), CGs (4), and GUI assets (6).")
