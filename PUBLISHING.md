# Publishing tonight's stories

The shelf holds three books, and each gets its own new story every night:

| book | folder | written in |
| --- | --- | --- |
| **Goodnight, Mehar** | `stories/en/` | English |
| **Gute Nacht, Mehar** | `stories/de/` | German |
| **शुभ रात्रि, मेहर** | `stories/hi/` | Hindi (Devanagari), with a Roman-letters line under each page |

The three stories of one night are three *different* stories in three different worlds,
so the books don't repeat each other. Before choosing, look at what each book already has
(and which outfit its last story used):

```sh
grep -h '"inspired_by"' stories/*/*/story.json
```

## 1. Start each story

```sh
python3 tools/new_story.py --book en "Mehar and the Talkative Tortoise"
python3 tools/new_story.py --book de "Mehar und der kluge Affe"
python3 tools/new_story.py --book hi "Mehar aur kauve ki chaal"   # Hindi title in Roman letters
```

Each creates `stories/<book>/<today>-<slug>/` with a `story.json`, a `make_art.py` and
placeholder pictures, and adds it to that book in `stories/index.json`.

## 2. Write it (`story.json`)

Everything a child hears is in the book's language. Fields:

| field | what goes in it |
| --- | --- |
| `book` | `en`, `de` or `hi` (filled in for you) |
| `title` | the title in the book's language (`hi` also needs `hi_roman`), plus `en` so parents can see it |
| `inspired_by` | where the story comes from, in the book's language: a classic tale's name, or "An original adventure in ..." |
| `themes` | any of `moon`, `animals`, `painting`, `nature`, `colours`, `stars`, `sea`, `numbers`, `friends`, `weather`, `food`, `music` |
| `learning` | the lesson in a few words, in the book's language |
| `characters` | who appears: `[{ "name": "...", "who": "..." }]`, in the book's language |
| `pages` | 10 to 12 pages. Each has an `image` and `text` (book language). Hindi pages also have `roman`. Optional: one `word` in en/de/hi to tap and hear, and a short `say` line |
| `moral` | the moral under the book's key (`en`, `de` or `hi`; Hindi also `hi_roman`) |
| `questions` | three questions to talk about before sleep, under the book's key (Hindi also `hi_roman`) |

Story guide (written for a 6-year-old listener):

- **Mehar steps into an imaginary world.** Any story that suits a little girl works, as
  long as Mehar is *inside* it and it is fun. She doesn't just watch: she notices things,
  asks questions, makes a mistake now and then, and helps decide how it ends. Mix it up
  from night to night, and keep the three books on three different kinds of story:
  - *Made-up adventures in magical places:* a kingdom in the clouds where the rain has
    gone missing, a city under the sea, a village inside a snow globe, the toy shop that
    wakes up at midnight, a train that only runs on moonbeams, a garden where the
    vegetables are shy, a painting she climbs into, a castle of sleepy dragons, the
    moon's own bakery, a library where the books talk, a planet of giant friendly
    snails, a circus of tiny insects.
  - *Classic tales, retold gently, with Mehar in them:* Panchatantra, Jataka and
    Hitopadesha fables, Akbar–Birbal and Tenali Raman riddles, Aesop, the Brothers
    Grimm and Andersen (softened), folk tales from anywhere in the world. These are
    welcome but no longer the main menu: aim for no more than one classic tale a night
    across the three books.
  - *Everyday feelings in a magic coat:* being scared of the dark, sharing a favourite
    toy, waiting your turn, saying sorry, trying again after a mistake, being brave at
    something new, telling the truth when it's hard.
- **Less text, more pictures.** About 20 to 35 words a page (the checker stops at 60).
  Let the picture tell half the story.
- **A moral that is earned.** The lesson comes out of what happens, then is said plainly
  on the moral page. Good themes: kindness, honesty, courage, cleverness over strength,
  thinking before acting, sharing, patience, saying sorry, trying again, listening, not
  trusting flatterers, standing up for friends, teamwork, looking after nature.
- **Twists and turns.** At least one surprise the listener can guess at ("Can you guess?"
  / "Was glaubst du?" / "बताओ, क्या हुआ होगा?"), and one moment where it could go wrong.
  Good twists: the scary monster turns out to be lost and lonely, the "treasure" is
  something simple, the helper was the culprit, Mehar's first plan fails and she needs a
  second one, the smallest friend saves the day.
- **Gentle endings.** Nothing truly scary or sad stays. Keep the lesson but soften the
  ending: the bully is humbled and changes, nobody gets eaten or hurt.
- **Fun to read aloud.** Dialogue, sound words (SPLASH! PLATSCH! छपाक!), a repeated line
  or a little rhyme the child can join in on.
- **Mehar's world:** she loves animals, the moon, painting and nature. Regular friends:
  Hasi the bunny, Moti the elephant, Uhu the owl, Chanda Mama the moon, and Raja Singh the
  lion, now reformed. New characters are welcome and can come back in later stories.
- **Good German and Hindi.** Simple, natural children's-book language, not word-for-word
  translation. Hindi uses feminine forms for Mehar (मेहर बोली, वह गई).
- Always end with Mehar back home and sleepy.

`inspired_by` says where the story comes from: the classic tale's name, or for a new story
something like "An original adventure in a snow-globe village".

## 3. Draw it (`make_art.py`)

Pictures are SVG drawings built from `tools/storyart.py`, so Mehar looks the same every
night. The kit has:

- `mehar(x, y, s, mood=..., outfit=..., hair=..., hat=..., arms=..., cape=colour, holding=svg, legs=True, brush=colour, flip=False)`, see *Dressing Mehar* below
- `mehar_in_bed(...)`, `lantern()`, `wand()` (for `holding=`), `moon(..., mood="happy|sad|sleepy", grey=False)`, `owl`, `bunny`, `elephant(rider=...)`, `lion(mood=...)`, `cloud(mood, rainbow)`, `firefly`, `paintbox`, `tree`, `flower`, `star`, `well`, `rock`, `magic_book`
- backgrounds: `sky("night|grey|dusk|day|painted")`, `hill`, `forest`, `jungle`, `bedroom`, `window_frame`, `moonbeam`, paint `stroke`s, `zzz`

### Dressing Mehar

Mehar should look like herself in every story (her bob and side fringe, big dark eyes,
rosy cheeks, wide smile), but **not wear the same clothes or the same face every night.**

- **Pick one outfit per story that fits its world**, and keep it for the whole story (the
  bedtime page can switch to `pyjama`). Don't reuse the outfit the book's previous story
  used. Several come from her own clothes in family photos:

  | outfit | looks like | good for |
  | --- | --- | --- |
  | `dress` | red pinafore, white Peter Pan collar | everyday adventures |
  | `kurta` | red festive kurta with a white-and-gold print | festivals, palaces, Indian tales |
  | `kurta_green` | green kurta with gold dots | gardens, forests, celebrations |
  | `coat` | navy puffer coat, blue snow boots | snow, mountains, cold nights (try `hat="bobble"`) |
  | `sweater` | grey jumper with a white lace band | autumn, libraries, cosy places |
  | `romper` | pink striped summer romper (try `hair="pigtails"`) | beaches, summer, sea |
  | `gown` | white tulle princess gown with roses (try `hair="headband"`, `hat="tiara"`) | castles, balls, fairy worlds |
  | `teddy` | black satin suit with teddy patches | toy shops, night adventures |
  | `pyjama` | blue pyjamas with stars | bedtime, dreams |
  | `raincoat` | yellow raincoat, red wellies | rain, storms, puddles |
  | `explorer` | khaki tunic, satchel, boots (try `hat="sunhat"`) | jungles, deserts, treasure hunts |
  | `astronaut` | white space suit (with `hat="space"`) | the moon, stars, planets |

  `hair`: `bob` (her usual, with the pearl clip), `bun`, `sprout`, `pigtails`, `headband`.
  `hat`: `crown`, `tiara`, `bobble`, `sunhat`, `flower`, `space`. `cape="#7f5af0"` adds a
  little cape for brave or magical moments.
- **Give her real feelings, page by page.** Use `mood=` and **at least four different
  moods in a story**, following what happens: `happy`, `joy`, `laugh`, `cheeky` (her
  tongue-out giggle), `surprised`, `amazed`, `curious`, `thinking`, `worried`, `scared`,
  `sad`, `cross`, `determined`, `shy`, `proud`, `sleepy`, `asleep`. You can still set
  `eyes=`, `mouth=`, `brows=` and `look=` yourself to fine-tune one.
- **Vary her pose too:** `arms="down|wave|up|hold|hips|cheeks|point|brush"`.
- Run `python3 tools/wardrobe_sheet.py /tmp` to draw every outfit and face on two
  reference sheets (`wardrobe.svg`, `moods.svg`) and pick from them.

When a story needs an animal or thing the kit doesn't have yet (a monkey, a crocodile, a
tortoise, a crow...), add a new function for it to `tools/storyart.py` in the same flat,
friendly style, so later stories can use it too. Never change how existing pieces look
by accident: old stories keep their SVGs, but new ones should match.

Run `python3 make_art.py` inside the story folder to redraw. Never use real photos of
Mehar as story pictures. Her look is in `MEHAR` at the top of `tools/storyart.py`.

## 4. Check and publish

```sh
python3 tools/check_stories.py
git add -A stories tools && git commit -m "Tonight's stories: <en title> / <de title> / <hi title>" && git push origin main
```

GitHub Pages publishes within a minute or two, and each book shows its new story as
*Tonight's story*. A scheduled task does all of this every evening at about 7 PM
Berlin time.
