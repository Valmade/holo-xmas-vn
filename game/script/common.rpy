# ============================================================================
# Holo Christmas VN — Common Route (common.rpy)
# Option B (~2,200 words) | Scenes: c01 - c04
# ============================================================================
# EXPECTED SKELETON DEFINITIONS (in Omega's script.rpy / characters.rpy / images.rpy / audio.rpy):
#   define h = Character("Holo", color="#E9A252")
#   # Unadorned narration "..." uses ADV narrator; NVL overlays use built-in nvl_narrator + nvl clear.
#   default persistent.endings_seen = set()
#   default common_tone = ""      # "sincere" | "banter"
#   default branch = ""           # "b1" | "b2" | "b3"
#   default b_mid = ""            # "open" | "guarded"
#   default b_climax = ""         # "devoted" | "warm" | "guarded"
#
# EXPECTED IMAGE TAGS (per SCRIPT_BIBLE.md §3):
#   Sprites: holo coat|hearth + neutral|smug|tease|annoyed|wistful|soft|blush
#     (Note: ART_DIRECTION.md uses pose_neutral/pose_smug/pose_bashful + smug/playful/deadpan/
#      pout/flustered/melancholy/reverent/warm_smile — alias in images.rpy as needed.)
#   BGs:     bg_snow_street, bg_hearth_room, bg_market_inn, bg_chapel_midnight
#   CGs:     cg_01_first_snow, cg_02_apple_toast, cg_03_candlelight_nave, cg_04_star_and_hearth
#
# EXPECTED AUDIO PATHS (per SCRIPT_BIBLE.md §3.3):
#   BGM:     audio/bgm_hearth.ogg, audio/bgm_banter.ogg, audio/bgm_silent_night.ogg
#   SFX:     audio/sfx_snow_door.ogg, audio/sfx_mug_clink.ogg, audio/sfx_church_bell.ogg,
#            audio/sfx_fire_crackle.ogg
# ============================================================================

label common_start:

    # ------------------------------------------------------------------------
    # Scene c01 — Christmas Eve Snowfall (~550 words)
    # ------------------------------------------------------------------------
    scene bg_snow_street with fade
    play music audio.bgm_hearth fadein 1.5

    "Christmas Eve has a particular sound once the shops bolt their shutters and the wind decides to get serious."

    "It is not quite silence. It is the hush of snow swallowing footsteps, distant carriage wheels, and the last stray chatter from the market square."

    "I tuck my chin deeper into my wool collar and shift the brown paper sack to my other arm. Six honeycrisp apples, a loaf of rye, and a small jar of cloves."

    "A bachelor's holiday haul. Not exactly a banquet, though if anyone on a late-night winter thread asked, I would call it peak comfy minimalism and pretend I planned it that way."

    "Overhead, the iron streetlamps cast soft amber pools across the cobblestones. Every flake that drifts through the light looks like static on an old warm CRT, slow and strangely peaceful."

    "I am two doors down from my own stairwell when I hear a very distinct, very indignant sniffle coming from the shadowed awning of the closed tailor's shop."

    "Not a sob. More the outraged huff of someone who has been personally insulted by the weather and expects an apology from the sky."

    "I slow down and peer into the alcove."

    show holo coat annoyed with dissolve

    "A young woman stands pressed back against the timber shutters, wrapped in a dark winter cloak with a burgundy scarf wound up to her chin."

    "Her hood has slipped half an inch back. Perched neatly above her chestnut hair are two pointed wolf ears, dusted with melting frost and currently twitching in pure irritation."

    "I blink once. Twice. My brain runs through three different anime tropes, discards all of them as unhelpful, and settles on basic cold-weather triage."

    "Either I have finally crossed the threshold from sleep-deprived winter posting into full hallucination, or someone with very real, very freezing ears is glaring straight through my paper sack."

    h "You are staring, foolish male. And worse, you are holding something that smells outrageously of roasted sugar and orchard fruit while standing in my windbreak."

    show holo coat smug with dissolve

    "Her voice is warm, crisp, and carries the effortless cadence of someone who expects the room to lean in when she speaks."

    "Even shivering, she tilts her chin up as though I am the one who wandered into her parlor without knocking."

    "I look down at the paper sack, then back up at the pair of ears that just swiveled toward the rustle of the brown paper."

    "\"They're honeycrisps,\" I say. \"And a cinnamon bun the baker threw in because he wanted to lock up early. Are you alright out here?\""

    show holo coat annoyed with dissolve

    h "Hmph. 'Alright' is a word invented by people with dry boots and a hearth behind them."

    h "This wise wolf merely misjudged how quickly the merchant carts would clear the square once the bells started. A temporary inconvenience."

    "Her tail—thick, chestnut, and tipped with cream—shifts restlessly behind her cloak as a fresh gust whips sleet under the awning. She catches herself before she shivers, pride wrestling the December wind to a draw."

    "I glance toward my own timber doorway thirty paces down the lane. Warm brick, a banked fire, a kettle that boils in five minutes, and a quiet flat that has been a little too quiet since November."

    "Normally I would overthink this for twenty minutes, talk myself out of it, and regret it over cold noodles. Tonight, the snow makes the choice simple."

    "\"My place is thirty steps down the street,\" I tell her, gesturing with my elbow. \"Fire's still lit, cider's on the shelf, and I'm not going to eat six apples by myself before New Year's.\""

    show holo coat neutral with dissolve

    "Her amber eyes narrow—not hostile, just sharp, measuring me with a weight that feels far older than the face she wears."

    h "A stranger offering hearth and apples on a freezing eve. Either you are a terrible merchant who does not know the price of kindness, or you are running a very sloppy scheme."

    "\"Mostly just a guy who hates watching good wool soak through,\" I answer. \"No ledger, no catch. Come warm up.\""

    show holo coat tease with dissolve

    "For a second she only watches the snow drift between us. Then one corner of her mouth curls upward, revealing the faintest flash of a canine."

    h "Well, then. If a mortal insists on paying tribute to the Wisewolf of Yoitsu, it would be terribly rude to refuse. Lead on, then—and walk briskly. My toes are staging a rebellion."

    # ------------------------------------------------------------------------
    # Scene c02 — Hearth, Cider & Choice C1 (~550 words)
    # ------------------------------------------------------------------------
    play sound audio.sfx_snow_door
    scene bg_hearth_room with dissolve
    play sound audio.sfx_fire_crackle

    "The latch clicks shut behind us, cutting off the wind in one heavy wooden thud."

    "My flat is nothing grand: dark timber beams, a brick hearth with embers still glowing orange beneath the ash, a battered table, and a shelf of paperback novels stacked beside an old beige CRT humming softly in the corner."

    "I kick my boots onto the mat, toss two split birch logs onto the coals, and coax the flame back up with the poker until the room fills with resinous warmth."

    show holo coat neutral with dissolve

    "Behind me, Holo shakes snow from her cloak like a cat that refuses to admit it got wet. Her gaze sweeps the room—the hearth, the kettle, the books, the glowing glass screen on the desk."

    h "Hm. Small, cluttered, and smelling faintly of cedar smoke and old paper. I have slept in far worse inns, and paid coin for the privilege."

    "She unfastens her burgundy scarf and lets the heavy cloak slide from her shoulders, draping it cleanly over the back of my best chair before claiming the seat closest to the fire."

    show holo hearth smug with dissolve

    "Without the heavy wool, her linen tunic and shawl look right at home against the brick hearth. She stretches her boots toward the fender and lets out a quiet, involuntary sigh that her proud expression immediately tries to disown."

    "\"Make yourself comfortable,\" I say dryly, setting the paper sack on the table. \"I'll just pull up the stool.\""

    show holo hearth tease with dissolve

    h "Wise of you to know your station so quickly. Now—what of that cider you boasted of? A wolf's patience shrinks in direct proportion to the smell of cloves."

    "I pour cloudy orchard cider into a battered saucepan, drop in two sticks of cinnamon, a pinch of cloves, and thin slices of the crispest apple from the sack, then hang it over the hearth hook."

    "While it warms, I glance over at her. Firelight catches the gold in her amber eyes and the neat leather wheat pouch resting against her collarbone."

    "She really is here. Sitting in my chair on Christmas Eve, warming her palms and inspecting my bookshelves like a medieval critic."

    show holo hearth neutral with dissolve

    h "You have been quiet for ten whole seconds, male. Are you calculating what to charge me for the firewood, or simply realizing you let a wolf into your pantry?"

    "She leans an elbow on the armrest, resting her chin in her palm, watching me with playful calculation. It is the exact moment where I usually deflect with a joke—or say what I actually mean."

    menu:
        "Tell her honestly that you're glad for the company tonight.":
            $ common_tone = "sincere"
            "\"Neither,\" I say, stirring the steaming cider slowly. \"Honestly? Christmas Eve in an empty room gets heavy after sundown. I'm just glad someone's sitting across the fire.\""

            show holo hearth blush with dissolve

            "Her ears twitch—a tiny, betrayed flicker before she smooths her expression back into regal composure."

            show holo hearth smug with dissolve

            h "Hmph. Saying something that plain without a shred of cunning... you really are hopeless at bargaining. What if I were the sort of beast who demanded half your larder for the honor of my company?"

            "\"Then I'd ask you to leave me one slice of rye for breakfast.\""

            show holo hearth soft with dissolve

            "The smirk softens into something quieter, gentler, as her gaze drops to the hearth flames."

            h "Foolish male. Still... I suppose a warm fire is wasted when only one pair of hands holds a mug."

        "Keep it dry—charge her a steep tax in witty conversation for the cider.":
            $ common_tone = "banter"
            "\"Oh, I'm definitely charging you,\" I say, tapping the wooden spoon against the pot rim. \"Two good stories from the road and at least one honest opinion on whether my cider passes inspection.\""

            show holo hearth smug with dissolve

            "That earns a delighted glint in her amber eyes. Her tail gives one brisk, approving sweep beside the chair."

            h "Aha! There is the merchant's spine hiding under all that soft-hearted charity. Good. Free gifts always taste faintly of debt, whereas a fair trade goes down smooth."

            "\"Then consider the first mug an advance against your reputation as the Wisewolf.\""

            show holo hearth tease with dissolve

            h "Careful with your wagers, boy. My tongue is sharper than any spice in that pot, and I have never yet lost an evening's banter to a mortal."

    # ------------------------------------------------------------------------
    # Scene c03 — First Snow & Spiced Apple (~600 words, cg_01_first_snow)
    # ------------------------------------------------------------------------
    play sound audio.sfx_mug_clink

    "I ladle the steaming cider into two thick ceramic mugs and hand her the fuller one, along with a fresh honeycrisp polished on my sleeve."

    "She takes the apple first, turns it once in her fingers with the reverence of a jeweler grading a ruby, and bites in with an audible, satisfying crunch."

    show holo hearth soft with dissolve

    h "Mm... crisp, sweet, with just enough tartness at the back to keep it honest. You may keep your life, male."

    "\"High praise. I'll frame it next to my diploma.\""

    "She takes a slow sip of the cider, letting the steam rise across her face. Outside, the snow has thickened into broad, lazy flakes that cling to the corners of the leaded windowpane."

    "Farther down the hill, the choir at the stone parish church begins a rehearsal—just a faint thread of voices carrying through the frost, half-swallowed by the wind."

    "Holo pauses with the mug halfway to her lips. Her ears swivel toward the frosted glass, and for a heartbeat, the playful teasing drains right out of her posture."

    $ unlock_cg("cg_01_first_snow")
    scene cg_01_first_snow with dissolve

    "She rises and steps to the window, still holding the red apple in one hand while the hearthlight paints a warm rim along her cloak and amber eyes."

    "Behind the frost-rimmed glass, snow swirls in thick white ribbons under the lantern glow. Against the dark winter night, she looks both impossibly close and centuries away."

    h "Every winter, mortals do the same peculiar thing."

    "Her voice drops to a quiet murmur, losing its theatrical edge."

    h "The days grow short, the fields go dead, the wind bites straight through wool and bone... and instead of curling up in the dark to wait it out, you hang pine boughs over your doors and light candles in the windows."

    h "You sing songs about a child born in a stable, of all places, as if a single night of warmth could outargue the whole weight of winter."

    if common_tone == "sincere":
        "\"Maybe that's the point,\" I say quietly from beside the hearth. \"If we waited until the cold made sense, nobody would ever light a candle.\""

        h "Hm... there you go again, answering a wolf's riddle with plain words. You make it very hard to stay cynical."
    else:
        "\"Beats staring at the wall and writing a manifesto about how cold December is,\" I answer, leaning against the mantle. \"Though if you're grading mortals on stubbornness, we do have a strong track record.\""

        h "Stubbornness I understand well enough. It is the hopefulness underneath that always catches this wise wolf off guard."

    "She traces a small arc in the condensation on the glass, watching the snow drift past the streetlight."

    h "I have watched many winter feasts come and go. Taverns roar with laughter until midnight, ledgers close, coins clink, and by morning the ashes are cold and everyone hurries back to counting what they are owed."

    h "It is a lovely trick, Christmas Eve. Warm enough to make even a sensible wolf forget for an hour that seasons always turn."

    "There is no self-pity in how she says it—that would be beneath her. Just the flat, weathered honesty of someone who has outlived too many good fires and learned not to lean too close to the next one."

    "I watch her silhouette against the frost, and for once my usual wall of dry commentary has nothing clever to add. Just a quiet, stubborn wish that tonight does not end like the ones she remembers."

    scene bg_hearth_room with dissolve
    show holo hearth wistful with dissolve

    "She turns back from the window, catches my look, and immediately lifts her chin a fraction to restore order."

    show holo hearth smug with dissolve

    h "Do not pull that solemn face at me, fool. I am not asking for a sermon or a handkerchief. I am merely pointing out that your cider is getting cold while we philosophize."

    if common_tone == "sincere":
        "\"Fair point,\" I say with a small smile, tapping my mug against hers. \"No sermons. Just warm cider and a quiet night.\""
    else:
        "\"Wouldn't dream of lecturing a paying guest,\" I reply, raising my mug. \"Especially one who still owes me two stories.\""

    show holo hearth soft with dissolve

    "She takes another sip, the tension easing from her shoulders as the fire pops softly in the grate."

    # ------------------------------------------------------------------------
    # Scene c04 — Eight O'Clock Bells & Choice C2 (~500 words)
    # ------------------------------------------------------------------------
    play sound audio.sfx_church_bell

    "Across the rooftops, the bronze bell of Saint Jude's strikes eight—eight slow, resonant notes that roll over the snow-muffled street and vibrate faintly in the window glass."

    "In the silence after the final chime, the whole night seems to open like a crossroads."

    show holo hearth neutral with dissolve

    "Holo tilts her head, one ear angled toward the street, the other toward the crackling hearth."

    h "Eight o'clock already. Down in the square, the Christmas Eve market stalls will be running their last bargains before the merchants pack up for Midnight Mass."

    show holo hearth tease with dissolve

    h "Meanwhile, the bells are already warning the parish that the chapel doors will open before long. And here inside, your birch logs are burning down to the finest bed of roasting coals."

    "She eyes me over the rim of her mug, amused and genuinely curious."

    if common_tone == "sincere":
        h "You invited me in without a plan, honest male. So tell me—how do you actually mean to spend the rest of this Christmas Eve?"
    else:
        h "Well, merchant? You set the terms of the evening. Do we take our sharp tongues out to the square, step into the candlelight, or guard this fine hearth until dawn?"

    "I look at the frosted window, the glowing coals, and the chestnut-haired wolf sitting across from me as if she has always belonged in this winter evening."

    "Three very different nights wait on the other side of this breath."

    "Down in the market inn, lanterns are swinging over crates of spiced apples and merchants are still trying to squeeze one last silver coin out of the holiday rush—right in Holo's element."

    "Up the hill at the stone parish chapel, the choir is warming up and beeswax candles are being lit along the nave for Midnight Mass—quiet, ancient, and unhurried."

    "Or we stay right here in this warm timber room, let the snow bury the doorstep, and talk away the small hours with cocoa, old music, and nowhere we have to be."

    "I set my mug down on the scarred oak table and decide."

    menu:
        "Walk down to the Christmas Eve market and tavern—she's eyeing the cider stalls anyway.":
            $ branch = "b1"
            "\"Grab your cloak,\" I say, reaching for my coat by the peg. \"If the Christmas Eve stalls are running last-call bargains, it'd be a crime to let a Wisewolf miss the action.\""

            show holo hearth smug with dissolve

            h "Hah! Now you speak a language this wolf understands. Keep your coin purse close, foolish male—tonight you are going to learn how a real merchant reads a winter crowd."

            jump branch1_start

        "Walk over to the old stone parish chapel for Midnight Mass.":
            $ branch = "b2"
            "\"What do you say we walk up to the parish chapel?\" I ask quietly. \"Midnight Mass is peaceful when it snows like this, and the choir's actually good.\""

            show holo hearth wistful with dissolve

            "For a second her ears lower, caught off guard by the simplicity of the offer. Then she reaches for her burgundy scarf."

            show holo hearth soft with dissolve

            h "A wolf stepping into a house of bells and candles on Christmas Eve... well. If you are bold enough to walk beside me through the doorway, I suppose I can see what all this fuss about a manger is worth."

            jump branch2_start

        "Stay right here by the fire, put the kettle on, and ride out the snowstorm together.":
            $ branch = "b3"
            "\"Honestly? The wind sounds miserable out there, and the fire's just hit peak comfy,\" I say, gesturing toward the kettle. \"Let's stay in, raid the cupboard, and ride out the snowstorm.\""

            show holo hearth tease with dissolve

            "Her tail curls contentedly around the leg of the chair, and her amber eyes gleam in the firelight."

            h "A man who knows the value of a warm hearth over cold cobblestones. Very well—put the kettle on, then. If we are snowbound together, you had better keep this wolf entertained until dawn."

            jump branch3_start
