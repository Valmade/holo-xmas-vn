# Holo Christmas VN — Phase 1 Art & VN Direction Spec

**Scope:** Phase 1 design & visual direction only (no assets generated yet).  
**Target:** ~45-minute single playthrough (Option B), 3×3 branching (9 endings), 2000s/2010s `/a/`-era Ren'Py visual novel starring Holo (*Spice & Wolf*), wholesome Christian Christmas themes, all visual assets — Holo's character sprites, the 4 wintry backgrounds, and the 4 full-screen CG stills — built on **Vanilla's generated color art → traced ASCII pipeline** (monospace grid + `.regions.txt` color maps).

---

## 1. 2000s/2010s Ren'Py VN UI Spec

### 1.1 Resolution & Aspect Ratio
- **Canvas:** `1280×720` (16:9 early-HD, *Katawa Shoujo* / *Clannad* HD / *Steins;Gate* era) — gives generous horizontal breathing room for monospace ASCII sprites and readable 2-column galleries without cramped text.
- **Character Stage Zone:** Centered `x = 640`, anchored to bottom of viewport (`yalign 1.0`, `yoffset 18`) so Holo's bust/waist sits cleanly above the ADV textbox with ears clear of the top frame (`y >= 48px`).
- **Global Mood Layer:** Subtle radial vignette (`#090B12` at 32% edge opacity) plus a soft dark drop-scrim behind Holo's stage zone (`x = 380–900`) so her brighter foreground ASCII glyphs separate cleanly from the dimmer traced-ASCII backgrounds.

### 1.2 Palette & Typography
- **UI Base:** Deep midnight slate `#0E111A` (86% opacity) with warm brass/gold hairlines `#C8A25A` (1px inner, 2px outer frame) and subtle parchment-ivory text `#F2ECE1`.
- **Speaker Nameplate:** Floating left-aligned tab docked to top-left of ADV box (`x = 96, y = 496`), background `#181C28` (94% opacity), gold border `#C8A25A`.
  - Holo name color: `#E89B4C` (warm harvest amber)
  - Protagonist / narration: no nameplate (classic ADV), italic `#D9D2C5` for internal `/a/` monologue
  - Side voices (Innkeeper / Priest): `#9CB2C9` (muted winter slate-blue)
- **Fonts (bundled open-source, 2000s fansub/VN feel):**
  - Dialogue & Narration (ADV/NVL): `Source Serif 4` or `Libre Baskerville` — Desktop: `28px` ADV / `30px` NVL; Mobile/Touch (`renpy.variant("small")`): `34px` ADV / `36px` NVL (`+8` line spacing, subtle `#000000` 1px/2px drop shadow) so text stays crisp and effortless to read on 5.5"–6.7" phone screens in landscape or scaled portrait.
  - UI Chrome / Quick Menu / Gallery Labels: `Inter` or `IBM Plex Sans` (15px–18px, tracked `+0.04em`).
  - ASCII Sprite Renderer: `JetBrains Mono` or `DejaVu Sans Mono` (strictly fixed-width, crisp hinting, zero ligatures).

### 1.3 ADV Textbox (Default Gameplay)
- **Geometry:** Desktop `1120×196` (`x = 80, y = 504`); Mobile/Touch (`small` variant) expands to `1220×230` (`x = 30, y = 474`) with generous padding so larger 34px dialogue fits cleanly without clipping. 4px subtle corner radius, bevel-style double border (outer `#C8A25A` 70%, inner `#F2ECE1` 18%).
- **Text Area:** Padding `28px` top/bottom, `36px` left/right; max 3 lines per click (~65–72 chars/line) for snappy 2000s pacing.
- **CTC (Click-to-Continue) Icon:** Small animated wheat-ear / six-point snowflake glyph (`18×18px`, `#E8C476`) pulsing gently (`alpha 0.35 ↔ 1.0`, 1.1s loop) at the end of the current line or bottom-right corner (`x = 1164, y = 668`).
- **Quick Menu:** Desktop: centered strip along bottom border (`y = 682`), `Back | History | Skip | Auto | Save | Q.Save | Q.Load | Prefs`. Mobile/Touch (`small` variant): trimmed to high-value touch-spaced buttons (`Back`, `History`, `Auto`, `Save`, `Menu`) with `>= 48px` tall tap hitboxes and `18px` horizontal gaps so thumbs never mis-tap.
- **Choice Menu (Touch-Friendly):** Vertically stacked classic beveled bars — Desktop `760×64px` (`20px` gap); Mobile/Touch (`small` variant) `980×84px` (`24px` gap, `32px` label text) so every choice comfortably clears the 44–48pt mobile tap target even when scaled down on phone browsers. Dark slate `#121622` (92%), gold border (`#E8C476`) on hover/press + soft chime SFX, no hover-only hints.

### 1.4 NVL Full-Screen Overlay (Special Beats Only)
- **Usage:** Strictly reserved for (a) opening winter-eve prologue, (b) quiet Midnight Mass / Nativity reflection beats, and (c) ending epilogues. Never used for regular banter.
- **Styling:** Full-screen dark wash (`#080A11` at 78% opacity, 0.45s dissolve), centered reading column `820px` wide (`x = 230`), `y = 96` to `624`, faint top/bottom ornamental brass rule (`1px #C8A25A` at 40% opacity with centered star/cross ornament), generous paragraph spacing (`24px`).

### 1.5 Title Screen, 0/9 Ending Gallery & CG Gallery
- **Title Screen:** Snowfall particle overlay over `bg_town_street_night` (or blurred candlelit window), Holo silhouette/neutral sprite on the right third, left-aligned vertical menu (`Start`, `Load`, `CG Gallery`, `Endings (0/9)`, `Preferences`, `Quit`), warm serif title lockup with subtle subtitle.
- **Endings Gallery (`0/9 Endings`):**
  - **3×3 Grid Layout** matching the 3×3 branching matrix (`Theme Axis` rows × `Heart Axis` columns), `300×130px` cards with 24px gutters.
  - **Locked Card:** Dark etched card (`#121622`), muted gold border (30%), slot code (`1A`–`3C`), title `???`, and a one-line unlock hint (e.g., *"Follow the bells toward the chapel, and answer her with humility."*).
  - **Unlocked Card:** Displays Ending ID (`2C`), Ending Title, tiny thematic icon (wheat, hearth, star, bell), 1-line epilogue flavor quote, and a `Replay Epilogue` button.
  - **Completion Bonus:** Reaching `9/9` unlocks a tiny gold crown/wheat-wreath badge on the title screen + a short 5-line Holo meta-quip thanking the player.
- **CG Gallery (4 Full-Screen Stills):**
  - **2×2 Grid Layout** (`460×258px` 16:9 thumbnails, 32px gutters, centered).
  - Locked thumbnails show a frosty dark frame + `"Locked — Discover in story"`.
  - Clicking an unlocked CG opens a full-screen lightbox (`1280×720`) with caption toggle (`H` to hide UI) and left/right navigation.

---

## 2. Locked Asset List (Lean & Trace-Friendly for Vanilla Stage)

### 2.1 Holo ASCII Sprite Spec (Vanilla Pipeline)
- **Format:** `60×90` character grid (`.txt` + `.regions.txt`), traced from approved color source art via Vanilla's ASCII pipeline.
- **Locked Holo Color Palette (Regions):**
  - `h` Hair (chestnut/auburn): `#A85838` (shadow `#6E3420`, highlight `#D4825A`)
  - `e` Eyes (amber/ruby): `#E05A3A` / `#F0A840` catchlight
  - `s` Skin (warm ivory): `#F2D8C4`
  - `k` Blush: `#E87A86`
  - `f` Wolf ears & tail base (warm chestnut-tan): `#B56A45`
  - `t` Tail tip & inner ear fluff (cream-white): `#F0E6D6`
  - `c` Winter wool cloak (deep forest/charcoal): `#2B343B` (trim `#8C6B48`)
  - `w` Scarf & wheat pouch (burgundy-crimson & warm gold): `#8F2D36` / `#D9A74A`
- **3 Base Poses (Only 3 full-body/bust source illustrations to approve & trace):**
  1. `pose_neutral` — Standing straight, hands clasped near her leather wheat pouch/cloak lapels. Default dialogue & sincere scenes.
  2. `pose_smug` — Slight forward lean, chin propped on one hand (or arms folded), fluffy tail curled visibly beside her hip. Teasing, bargaining, `/a/` banter.
  3. `pose_bashful` — Gentle three-quarter turn, clutching her burgundy scarf or hugging her tail close. Dere breaks, vulnerability, Christmas Eve & romance beats.
- **8 Locked Expressions** (inpainted face-region swaps applied across poses; not 24 separate illustrations):
  1. `smug` — Half-lidded Wisewolf smirk, slight chin tilt.
  2. `playful` — Open grin with tiny canine fang, lively eyes.
  3. `deadpan` — Flat lidded stare, straight mouth (straight-man foil to protagonist's `/a/` thoughts).
  4. `pout` — Puffed cheeks, furrowed brows, ears angled back.
  5. `flustered` — Active `k` blush region, averted amber eyes, ears pinned slightly.
  6. `melancholy` — Soft downturned eyes, distant gaze, relaxed ears (centuries of winter/solitude).
  7. `reverent` — Quiet, wide-eyed gentle wonder, softened brow (candlelight, Nativity, Midnight Mass).
  8. `warm_smile` — Unguarded, genuine soft smile (eyes curved/closed), earned late-route & good/true endings.
- **Micro-Animation Clips (Vanilla clip style, 2–3 patch frames each):**
  - `blink` (open → half → closed, 2 patch frames per pose)
  - `ear_twitch` (upright → tilted/flicked, 2 patch frames)
  - `tail_sway` (left → center → right, 3 patch frames on `pose_smug` & `pose_bashful`)
- **Side Characters:** No full sprites. Innkeeper and Parish Priest are voice/dialogue-only (or optional 1-frame monochrome silhouette if needed) so 100% of ASCII tracing budget stays on Holo.

### 2.2 Traced-ASCII Wintry Backgrounds (4 Total)
All 4 environments follow the exact same **generated color art → traced ASCII** pipeline as Holo and the CGs (`~140×70` full-screen monospace grid + `.regions.txt`, rendered to `1280×720`), with strict foreground/background visual separation rules:
- **Separation Rules:** Cap BG glyph colors at **≤ 45–50% luminance** (dimmer, lower-contrast palette than Holo's bright foreground regions), favor lighter-weight characters (`.`, `:`, `-`, `~`, `/`, `\`, sparse `#`/`@` only in far corners), and apply a subtle darkened center-stage backing behind Holo's sprite so ASCII-over-ASCII never turns into visual soup.
1. `bg_tavern_hearth` — Warm timber medieval/early-modern inn interior; stone fireplace glow on left, wooden tables, mugs of spiced apple cider, frost-rimmed window showing snow outside. Dim BG palette: deep umber `#140F0C`, muted beam brown `#4D3828`, low-key hearth amber `#8A5124`.
2. `bg_town_street_night` — Snow-blanketed cobblestone market street on Christmas Eve; timber-framed gables, dim lantern pools, evergreen boughs, falling snow particle layer. Dim BG palette: midnight indigo `#0D1320`, muted slate snow `#4B586E`, soft lantern ochre `#8C6A36`.
3. `bg_chapel_interior` — Quiet stone village chapel during Midnight Mass / late evening; beeswax candles along wooden pews, simple carved Nativity crèche in soft warm light, stained glass barely catching moonlight. Dim BG palette: stone shadow `#0F121A`, muted pew wood `#3E3229`, soft candle gold `#9A7D4A`.
4. `bg_snowy_overlook` — Quiet hill/bridge on the edge of town looking over distant warm village lights under a clear winter sky (one prominent Bethlehem-style star). Dim BG palette: deep navy `#0A101E`, shadowed snow `#546278`, muted starlight `#B5A888` (star accent `#DFCFA6`).

### 2.3 Full-Screen ASCII CG Stills (4 Total)
Rendered at higher-density full-screen ASCII (`~140×70` monospace grid + `.regions.txt`, traced from approved 16:9 color illustrations) so they feel like genuine event CGs:
1. **`cg_01_hearth_cider` (Comfy / Banter Vibe — Act 1/2 Hearth):**  
   Holo seated across a rough wooden tavern table by firelight, elbows on the table, holding a steaming mug of spiced cider with a roasted honeyed apple beside her. Cheeky `playful` smirk, warm orange rim-light from the hearth, snow visible through the leaded glass behind her.
2. **`cg_02_snowy_walk` (Melancholy / Nostalgia Vibe — Act 2 Town/Charity):**  
   Side-profile medium shot under a glowing streetlamp in heavy snowfall. Holo looks up at the falling snow with her `melancholy` expression, cloak dusted white, scarf blowing gently; protagonist's lantern casts a warm pool at the edge of frame.
3. **`cg_03_candlelit_manger` (Reverent / Christian Christmas Vibe — Act 2/3 Chapel):**  
   Holo kneeling/leaning slightly near a humble wooden Nativity manger lit by beeswax candles. Warm gold uplighting catches her amber eyes (`reverent` expression) and wolf ears; quiet, awe-struck stillness—no irony, pure warmth.
4. **`cg_04_waifu_starlight` (`2C` Waifu / Romance True Ending CG):**  
   Intimate, completely wholesome Christmas morning / late-night embrace under the clear starry sky at the snowy overlook (`bg_snowy_overlook`). Holo leans her head gently against the protagonist's shoulder (POV-adjacent framing), wrapping her fluffy white-tipped tail around both of them against the cold, wearing her unguarded `warm_smile` with a faint `flustered` blush as dawn/starlight glints off the snow and a bright star shines overhead.

---

## 3. Audio, BGM & SFX Direction

### 3.1 BGM Tracks (5 Loopable Tracks, Folk-Chamber Winter Vibe)
*Reference mood: Spice & Wolf (Yoshino Hiroyuki) acoustic warmth + Key (Kanon/Clannad) wintry melancholy.*
1. `bgm_title_snowfall` — Solo celesta / music box + soft acoustic guitar arpeggio, gentle 3/4 waltz (~84 BPM). Sets cozy nostalgic 2000s VN tone.
2. `bgm_tavern_banter` — Lively medieval-folk fiddle, plucked lute/guitar, light bodhrán pulse (~112 BPM). Used for `/a/` banter, merchant jokes, apple-cider scenes.
3. `bgm_winter_solitude` — Sparse solo piano + warm cello sustain (~72 BPM). Used for Holo's quiet fears of time/loneliness and bittersweet branches.
4. `bgm_midnight_mass` — Soft chamber strings + distant warm choir pad playing a reverent original hymn-like progression (evoking *Silent Night* / *O Holy Night* mood without jarring modern synth, ~66 BPM). Used for chapel, Nativity, and faith-centered endings.
5. `bgm_christmas_morning` — Bright, tender acoustic guitar + flute + glockenspiel reprise of the title motif (~96 BPM). Used for `2C` Waifu True Ending and joyful endings.

### 3.2 SFX List (Minimal, Classic VN Polish)
- **UI:** `sfx_ui_hover` (tiny wooden tick), `sfx_ui_click` (soft warm chime), `sfx_choice_select` (clear bell-harmonic), `sfx_ending_unlock` (short 3-note music-box flourish).
- **Ambience (loopable low-mix beds):** `amb_hearth_crackle`, `amb_winter_wind`, `amb_chapel_quiet`.
- **Scene One-Shots:** `sfx_door_tavern` (heavy wood + small brass bell), `sfx_snow_steps`, `sfx_mug_clink`, `sfx_church_bells` (distant midnight peal), `sfx_tail_poof` (subtle soft rustle for comedic/flustered beats).

---

## 4. Mobile & Desktop Web Export Targets (GitHub Pages / Ren'Py Web)

To ensure smooth, fast-loading play on both **phone browsers** (iOS Safari / Android Chrome) and desktop browsers via GitHub Pages Ren'Py WebAssembly export:

### 4.1 Touch & Mobile UX Rules
- **Ren'Py Variants:** Use `renpy.variant("small")` / `renpy.variant("touch")` overrides for dialogue size (`34px` ADV / `36px` NVL), taller ADV box (`230px`), oversized choice bars (`980×84px`, `24px` vertical spacing), and streamlined quick-menu (`>= 48px` hitboxes).
- **No Hover-Only Interactions:** Every tooltip, gallery card, and choice state must work on direct tap; active/press highlight mirrors hover highlight.
- **Tap-Anywhere Advance:** Standard Ren'Py tap-anywhere advances dialogue; exclude a safe bottom margin around the quick-menu so scrolling/navigating on mobile Safari doesn't accidentally skip lines.
- **Gallery Touch Targets:** Endings 3×3 cards (`300×130px`) and CG 2×2 thumbnails (`460×258px`) are naturally thumb-friendly; add a large (`56×56px`) corner `Close (×)` button inside the CG lightbox rather than relying on Escape/right-click.
- **Orientation Note:** Design plays cleanly in landscape (recommended) and stays legible in portrait letterbox thanks to the `34px` mobile dialogue scale.

### 4.2 Lightweight Web Asset Budget (GitHub Pages)
Keep total game payload **under 25 MB** (ideally **12–18 MB** total including Ren'Py web runtime) for instant mobile loads:
- **ASCII Sprites & CGs:** Store as compact `.txt` + `.regions.txt` (or pre-baked `WebP` lossless/near-lossless sprites if text-grid rendering causes mobile FPS drops). Target `<= 40–80 KB` per baked sprite frame and `<= 180 KB` per full-screen ASCII CG (`< 2 MB` total for all Holo sprites + 4 CGs).
- **Traced-ASCII Backgrounds (4 Total):** Compact `.txt` + `.regions.txt` (or pre-baked `1280×720` `WebP` from the ASCII renderer for locked 60 FPS on mobile), target `100–160 KB` each (`< 700 KB` total).
- **Audio (Web-Safe & Lightweight):** Encode all 5 BGM loops and 3 ambient beds as `OGG Vorbis` (or `MP3` 128 kbps stereo for universal iOS Safari fallback — confirm Ren'Py Web build's preferred codec), keep BGM loops 45–75s (`~600–900 KB` each, `< 5 MB` total) and SFX as short mono `OGG`/`MP3` (`15–50 KB` each, `< 500 KB` total).
- **Particles & Transitions:** Cap falling-snow particle count at `<= 35` lightweight sprites on mobile (`renpy.variant("small")`) and use simple `dissolve` / `fade` transitions (no heavy shaders or per-frame blur) to hold a locked 60 FPS on phone browsers.
