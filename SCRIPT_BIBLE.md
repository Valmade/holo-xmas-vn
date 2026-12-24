# Holo Christmas VN — Script Bible (Phase 1)

- **Project:** `holo-xmas-vn` (`/workspace/projects/holo-xmas-vn/`)
- **Status:** Phase 1 Spec — Ready for User / Core Eng / Vanilla Stage handoff
- **Engine & Delivery:** Ren'Py (1280×720 virtual resolution, authentic 2000s/2010s ADV HUD) — **GitHub Pages static Web/WASM export as primary** (playable via link on phone + desktop browsers), standalone desktop release optional
- **Art Pipeline:** Vanilla's ASCII sprite engine (`*.txt` + `*.regions.txt` rendered via bundled monospace font)
- **Target Audience:** Oomfs & 2000s/2010s `/a/` anime-board crowd; free fan visual novel
- **Pacing Mode:** **Option B** — ~45 minutes per single playthrough (~7,200–7,400 words/run @ 160 WPM + pauses/transitions), **~29,200 words total** across 3×3 branches (9 endings)

---

## 1. Option B Word-Count & Pacing Targets

Reading pace assumption: **160 WPM** (standard VN pace accounting for ADV click rhythm, expression swaps, choice deliberation, BGM shifts, and CG holds).

| Segment | File (Phase 4) | Scenes | Target Words | Runtime / Playthrough |
|---|---|---:|---:|---:|
| **Common Route** | `script_common.rpy` | 4 (`c01`–`c04`) | **2,200** | ~13–14 min |
| **Branch 1 — The Merchant's Bargain** | `script_b1.rpy` | 4 (`b1_01`–`b1_04`) | **3,000** | ~18–19 min |
| **Branch 2 — Midnight Mass & Hearth** | `script_b2.rpy` | 4 (`b2_01`–`b2_04`) | **3,000** | ~18–19 min |
| **Branch 3 — Snowbound Nostalgia** | `script_b3.rpy` | 4 (`b3_01`–`b3_04`) | **3,000** | ~18–19 min |
| **9 Endings** (`e1a`–`e3c`) | `script_endings_b1/b2/b3.rpy` | 9 (2,000 ea; `e2c` 2,200) | **18,200** | ~12–14 min |
| **Single Playthrough Total** | Common + 1 Branch + 1 Ending | 9 scenes | **7,200–7,400** | **~45 min** |
| **Full Script Total** | All 3×3 paths | 25 scenes | **29,400** | ~2.5–3 hrs for 9/9 |

### Scene-Level Beat Budget
- **Common (`2,200w`):**
  - `c01` *(550w, `bg_snow_street`)*: Christmas Eve snowfall, cozy 2000s `/a/` narrator monologue, finding Holo sheltered from the wind.
  - `c02` *(550w, `bg_hearth_room`)*: Bringing her inside; warm cider, crisp banter, Choice `C1` (tone setter).
  - `c03` *(600w, `bg_hearth_room` + **`cg_01_first_snow`**)*: Holo's pride and quiet loneliness surface; spiced apple moment & hero CG reveal.
  - `c04` *(500w, `bg_hearth_room`)*: Evening bells chime; Choice `C2` locks Branch 1, 2, or 3.
- **Each Main Branch (`3,000w` = 4 × ~750w scenes):**
  - `bX_01` *(750w)*: Stepping into the branch's setting and central tension.
  - `bX_02` *(750w)*: Escalation + **Choice `X_C1`** (mid-branch inflection: sincere/engaged vs. guarded/ironic).
  - `bX_03` *(750w)*: Quiet emotional turn (`b2_03` triggers **`cg_03_candlelight_nave`**).
  - `bX_04` *(750w)*: Climax (`b1_04` triggers **`cg_02_apple_toast`**) + **Choice `X_C2`** (climax lock → resolves Ending `A`, `B`, or `C`).
- **Each Ending (`2,000w`, `e2c` = `2,200w`):**
  - Immediate payoff (~800w) → Christmas dawn / quiet aftermath (~800w) → closing reflection & Ending Card (~400w; `e2c` includes **`cg_04_star_and_hearth`** + optional 2-line veteran bonus if another ending is already unlocked).

---

## 2. Complete Flag Matrix, Choice Structure & 9 Ending IDs

### State Variables (`default` in `script.rpy`)
| Variable | Type | Initial | Purpose |
|---|---|---|---|
| `persistent.endings_seen` | `set[str]` | `set()` | Tracks unlocked ending IDs (`e1a`..`e3c`) for the 9/9 Ending Gallery. |
| `common_tone` | `str` | `""` | Set by `C1`: `"sincere"` or `"banter"`. Triggers 3–4 flavor callbacks; never blocks an ending. |
| `branch` | `str` | `""` | Set by `C2`: `"b1"`, `"b2"`, or `"b3"`. |
| `b_mid` | `str` | `""` | Set by `X_C1`: `"open"` (sincere/devoted) or `"guarded"` (ironic/defensive). |
| `b_climax` | `str` | `""` | Set by `X_C2`: `"devoted"`, `"warm"`, or `"guarded"`. |

### Deterministic Routing Rules (Zero Guide-Trap Math)
Every branch has **2 choices** (`X_C1` and `X_C2`) that deterministically resolve into its 3 endings:
- **Ending `XA` (Bad / Bittersweet):** `b_climax == "guarded"` (narrator hides behind irony/cynicism at the climax).
- **Ending `XB` (Normal / Comfy or Wholesome):** `b_climax == "warm"`, **OR** (`b_climax == "devoted"` and `b_mid == "guarded"` — sincerity came slightly too late for the peak ending, landing softly on the warm/comfy resolution).
- **Ending `XC` (Good / True Waifu for `2C`):** `b_mid == "open"` **AND** `b_climax == "devoted"`.
  - For **`e2c` (True Waifu Ending)**, both `B2_C1` and `B2_C2` are clearly written as honest, un-ironic choices so any player leaning into the heart of the route reaches `e2c` on a first blind run without a walkthrough.
  - **Bonus epilogue line in `e2c`:** if `len(persistent.endings_seen - {"e2c"}) >= 1`, Holo adds a brief knowing callback acknowledging the other winters/paths before the final CG hold.

### The 9 Ending IDs
| ID | Branch | Ending Title | Tier | Primary BG / CG | Core Beat |
|---|---|---|---|---|---|
| `e1a` | B1 | **Empty Ledger** | Bittersweet / Bad | `bg_snow_street` | Narrator stays ironic/transactional; Holo pays her "tab" with a smile and slips into the dawn snow. |
| `e1b` | B1 | **The Apple Tithe** | Normal / Comedic | `bg_market_inn` | Holiday wager spirals into a running debt of spiced apples until Epiphany; peak `/a/` comfy banter. |
| `e1c` | B1 | **Partners in Profit** | Good | `bg_market_inn` + `cg_02_apple_toast` | You outsmart a holiday swindle together and toast as equals by the tavern fire. |
| `e2a` | B2 | **Threshold of the Nave** | Bittersweet / Bad | `bg_chapel_midnight` | Narrator hesitates to invite her in; Holo respects the warmth from the doorway, hopeful yet unmoored. |
| `e2b` | B2 | **Silent Night, Wise Wolf** | Good / Wholesome | `bg_chapel_midnight` + `cg_03_candlelight_nave` | Candlelight Mass, carols, and sharing warm bread and cider with neighbors; quiet grace and fellowship. |
| `e2c` | B2 | **Beneath the Star & Hearth** | **True Waifu Ending** | `bg_hearth_room` + **`cg_04_star_and_hearth`** | Holo lowers her centuries-old armor, accepts an unmerited promise of home and covenant over temporary bargains, and chooses to stay with you. |
| `e3a` | B3 | **Static on the CRT** | Melancholic / Bad | `bg_hearth_room` | Doomer cynicism wins the night; Holo gently scolds the self-pity and leaves a single red ribbon by the door. |
| `e3b` | B3 | **Comfy Thread** | Normal / Comfy | `bg_hearth_room` | All-night cocoa, stories, and dry banter until Christmas morning sun hits the frost; classic `/a/` cozy thread energy. |
| `e3c` | B3 | **Next Winter's Promise** | Good / Devoted | `bg_hearth_room` → `bg_snow_street` | Honest confession of loneliness met with a sincere vow to meet every winter; warm runner-up romance. |

---

## 3. Asset Manifest (Sprites, CGs, Backgrounds & Audio)

### 3.1 Holo ASCII Sprite Matrix — 2 Poses × 7 Expressions (14 Sprites)
Aligns with Vanilla Stage's ASCII sprite engine (`<asset>.txt` + `<asset>.regions.txt`) and maps 1:1 to Ren'Py's `show holo <pose> <expr>`.

- **Poses (2):**
  1. `coat` — Winter wool cloak & scarf (outdoors, market/inn, chapel); ears alert, tail tucked/peeking.
  2. `hearth` — Cloak off, cozy indoor linen tunic & shawl (fireside scenes, confessions, `e2c`).
- **Expressions (7 per pose):**
  1. `neutral` — Calm, observant, slight knowing tilt.
  2. `smug` — Chin-up Wisewolf smirk, half-lidded eyes (winning banter, apple talk).
  3. `tease` — Playful grin, one ear cocked, amused glint.
  4. `annoyed` — Narrowed eyes, flattened ears, puffed cheek (narrator getting too cynical/smart).
  5. `wistful` — Soft distant gaze, ears slightly lowered (centuries passing, snow, quiet memory).
  6. `soft` — Guard down, genuine gentle smile, warm amber eyes (grace, sincerity, fellowship).
  7. `blush` — Flustered/touched, eyes glancing aside, ears warm & perked (romance beats, `e2c`, `e3c`).
  - *(Optional 8th if Vanilla Stage has headroom: `laugh` — open hearty laugh for `e1b`/`e3b`.)*
- **File naming convention:** `sprites/holo_<pose>_<expr>.txt` (+ `.regions.txt` for palette accents: amber eyes `#E9A252`, chestnut hair, warm cream highlights on dark obsidian `#141316` canvas).

### 3.2 Full-Screen ASCII CG Stills (4 CGs)
| CG ID | Placement | Visual Brief |
|---|---|---|
| `cg_01_first_snow` | Common (`c03`) | Holo framed by the frost-rimmed window/doorway, snow swirling outside, holding a red spiced apple as warm hearth light catches her cloak and amber eyes. |
| `cg_02_apple_toast` | Branch 1 (`b1_04` / `e1c`) | Across a lantern-lit inn table, Holo raising a steaming mug of spiced cider with a triumphant smug grin; apples and silver coins on the wood. |
| `cg_03_candlelight_nave` | Branch 2 (`b2_03` / `e2b`) | Midnight Mass candlelight: Holo standing quietly near a wooden pew/archway, warm taper glow reflecting in her eyes as she looks toward the nativity crèche. |
| `cg_04_star_and_hearth` | Ending `2C` (`e2c`) | **True Waifu CG:** Christmas morning by the dying embers; Holo leaning softly near your shoulder under a shared wool blanket, ears relaxed, gentle genuine smile, winter dawn/starlight through the frosted pane. |

### 3.3 Backgrounds (4 BGs) & Audio (3 BGM + 4 SFX)
- **Backgrounds (minimalist tinted ASCII / low-contrast duotone so Holo's ASCII sprite reads cleanly on top):**
  1. `bg_snow_street` — Quiet winter lane at dusk/night, falling snow, warm distant windows.
  2. `bg_hearth_room` — Cozy timber/brick room, fireplace, mugs on table, subtle shelf/CRT winter-night nod.
  3. `bg_market_inn` — Warm Christmas Eve tavern/market stalls, pine garlands, lantern glow, apple crates.
  4. `bg_chapel_midnight` — Stone-and-timber parish chapel at Midnight Mass, candles, pine boughs, soft stained-glass glow.
- **Audio (royalty-free / CC0):**
  - **BGM (3):** `bgm_hearth` (cozy acoustic/music-box winter loop), `bgm_banter` (lively folk/tavern pluck), `bgm_silent_night` (gentle solo piano/strings carol arrangement).
  - **SFX (4):** `sfx_snow_door`, `sfx_mug_clink`, `sfx_church_bell`, `sfx_fire_crackle`.

### 3.4 Web-First Portability, Mobile Browser & GitHub Pages Constraints
- **Primary target — GitHub Pages static export:** Built via `renpy web` as a 100% static bundle (relative asset paths, `.nojekyll` present, no server-side backend, no COOP/COEP-only hacks that break default GitHub Pages hosting). Standalone desktop build is optional.
- **Phone + Desktop browser UX:**
  - Must play cleanly from a direct URL in mobile Safari (iOS) and mobile Chrome (Android) as well as desktop browsers.
  - Touch-friendly ergonomics: generous choice button hit targets (≥48px effective height), legible ADV dialogue font size on ~390px–430px phone screens, tap-anywhere to advance, and non-cramped Quick Menu (`Back / History / Skip / Auto / Save / Prefs`) that stays reachable on touchscreens.
  - Handle mobile browser audio-unlock cleanly (start BGM after first user tap on Title / Start).
- **Lean web bundle budget (fast mobile first-load):**
  - Keep total exported game payload lean (**target ≤15–20 MB total**, excluding nothing needed for offline-style instant play after load; well below GitHub Pages file/site caps).
  - Audio: short seamless loops encoded in compact `.ogg`/Opus (≤64–96 kbps, ~300–600 KB per BGM track); lightweight `.ogg` SFX.
  - Visuals: pre-baked lightweight ASCII displayables / compact PNGs or direct canvas-rendered monospace grids (avoid per-frame Python text parsing in WASM and avoid bloated uncompressed bitmaps).
  - Virtual resolution: `1280×720`, bundled subsetted/compact fixed-width monospace font (e.g. JetBrains Mono / DejaVu Sans Mono) so ASCII grid alignment never drifts across mobile or desktop browsers.
- **Classic 2000s/2010s ADV UI:** Bottom translucent dark textbox with speaker nameplate, centered classic choice buttons, Quick Menu, and an **Ending Gallery (9/9)** screen reachable from Main Menu (persisted via browser `localStorage`/IndexedDB in Ren'Py Web).

---

## 4. Writing & Tone Guardrails

1. **Canon Wisewolf Holo Voice:**
   - Proud, sharp-tongued, playful, archaic-tinged cadence ("this wise wolf", "foolish male", teasing deflections) — never flanderized into generic tsundere or helpless waifu.
   - Underneath the pride sits real, centuries-old loneliness and fear of outliving mortals. She values wit, good food (especially apples and spiced drink), honesty, and someone who stands beside her as an equal rather than worshipping or pitying her.
2. **2000s/2010s `/a/` Weeb Narrator Voice:**
   - Comfy late-night imageboard warmth: dry self-aware humor, nostalgia for quiet winter nights, cozy anime/VN sensibilities, occasional understated board-era phrasing ("comfy", "anon-tier overthinking", CRT/winter-thread mood) — **zero** slurs, edgelord cruelty, or forced meme-spam.
   - Irony is the narrator's defensive armor; the emotional arc across branches is learning when to set the irony down and speak plainly.
3. **Wholesome Christian Christmas Themes:**
   - Sincere, grounded, and reverent — never preachy, lecturing, or Hallmark-saccharine.
   - Centers on the **Incarnation** (the Creator choosing the humility of a manger), **unmerited grace** (a gift rather than a merchant's ledger), **hospitality to the weary traveler**, and **covenant/faithfulness** — themes that naturally challenge and comfort an ancient harvest wolf who only knows transactional bargains.
4. **Direct-to-`.rpy` Discipline (Phase 4):**
   - Write directly in valid Ren'Py `.rpy` syntax (no separate prose draft conversion pass).
   - Keep textbox chunks crisp (**20–45 words per click**, max 3 lines in ADV box) with explicit `show holo <pose> <expr>` swaps on emotional beats.
   - Every branch file must pass `renpy lint` and headless 9-ending reachability QA in Phase 5.
