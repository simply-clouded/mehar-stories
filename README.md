# Goodnight, Mehar · शुभ रात्रि, मेहर · Gute Nacht, Mehar

*three books, a new picture story in each every night*

Bedtime picture books for Mehar, read aloud at night. The shelf holds three books, one
in English, one in German (Deutsch) and one in Hindi (हिंदी), and each gets its own new
story every evening. Every story stars Mehar as an illustrated character who steps into
an imaginary world: a cloud kingdom, a city under the sea, a toy shop at midnight, or a
classic tale like the Panchatantra fables, with twists and turns and a clear moral at the
end, written for a 6-year-old listener. She wears different clothes from story to story
and her face shows what she feels on each page. The themes come from what she loves: animals,
the moon, painting and nature.

It is built like the Raahi diary: a single page (`index.html`) shows a bookshelf with
the three books; open one to see its stories, and each story opens as a book you turn
page by page. A soft music-box lullaby plays in the browser, Read aloud speaks the page in
the book's language, and one coloured word a page can be tapped to hear it in English,
Deutsch and हिंदी.

## How it is laid out

- `index.html`: the shelf, the book, the lullaby and the tap-to-hear words.
- `stories/index.json`: the three books (`en`, `de`, `hi`) and each book's stories, oldest first.
- `stories/<book>/<date>-<slug>/story.json`: one story's words, in its book's language.
- `stories/<book>/<date>-<slug>/*.svg`: its pictures, one square picture per page plus a cover.
- `tools/storyart.py`: the drawing kit (Mehar, the moon, owl, bunny, trees, stars...).
- `tools/new_story.py`: starts tonight's story in one book from `templates/story/`.
- `tools/check_stories.py`: checks every story before it goes live.
- `lib/page-flip.js`: page-turn library ([StPageFlip](https://github.com/Nodlik/StPageFlip), MIT licence).

Each book and story has its own link, for example `…/#de` for the German book and
`…/#en/2026-11-26-mehar-and-the-lion-in-the-well` for one story.

To publish the nightly stories, see [PUBLISHING.md](PUBLISHING.md).

## The comics

A fourth book on the shelf, **Super Mehar**, is a comic with very few words: her white
hair clip turns into a star and she becomes a superhero. It opens in its own reader,
`comic.html`, where the panels pop in one by one, her cape flutters and the sound words
shake. The words can be switched between English, Deutsch and हिंदी, and a Sounds button
adds booms and whooshes. Comics are not part of the nightly stories.

- `comics/<comic>/<issue>/`: one issue. `cover.svg`, `cover-art.svg` (no title, for the
  shelf) and `01.svg`, `02.svg`..., all drawn by its `make_art.py`.
- `stories/index.json`, `comics`: the list of comics and their issues.
- `tools/comicart.py`: the inked drawing kit: `hero(pose=, face=, suit=)`, `dino()`, `Page.panel()`,
  `sfx()` for sound words and `bubble()` for speech.

To make a new issue, copy an issue folder, change its `make_art.py`, run it, and add the
issue to `stories/index.json`.

## Privacy

This is a public site about a young child, so it is careful by design:

- **No photos of Mehar are stored here or published.** Her family's reference photos
  were used only to decide how the illustrated Mehar looks (her bob and fringe, the hair
  clip, and the kinds of clothes she wears, like her red pinafore, festive kurtas and
  winter coat). Only the drawings are public.
- `.gitignore` blocks common photo formats and a `private/` folder, and
  `tools/check_stories.py` fails if a photo file appears in the repository.
- Only her first name appears. No surname, birthday, school, city or other identifying
  detail goes into a story.
- The page asks search engines not to index it (`noindex`), so it is shared by link.
  Anyone with the link can still see it.

## Viewing it locally

The page loads its stories with `fetch`, so open it through a small web server:

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

## Going live

In the repository's **Settings → Pages**, choose *Deploy from a branch*, branch `main`,
folder `/ (root)`. The site then lives at `https://simply-clouded.github.io/mehar-stories/`.
