---
name: article-image
description: Use when drawing, changing or checking the image of an article or topic on codenotfound.com, for example before a new tutorial is merged, when its README check fails on a missing image, when an article still shows the image of its repo, or when a new tutorial repo is added. Adds the drawing to tools/card_images.py, centres it, and checks it in light and dark mode.
---

# Article image

Every article and topic has one image. It's on its card, and at the top of its page. The images are SVG files in `assets/img/tutorials/`, drawn by code: never edit them by hand, and never use an image generator.

## Inputs

- The name of the article: its folder in the tutorial repo, such as `spring-kafka-json`. For a topic, the name of the repo.
- What it teaches: read its README, and note the one thing that sets it apart from the other articles of its topic.

**The image comes before the tutorial.** It is merged here first, so read a new tutorial from its pull request: check out its branch in `../<repo>`, and add `--local` to `sync_tutorials.py` and `preview.py`. The folder name must be final, as the image is found by that name.

**Guides of one kind can share an image.** This is only for articles in `content/blog/`, such as the JDK installation guides: `featureimage` in their front matter names the image, such as `img/tutorials/java-install.svg`. Look for one that fits before you draw a new one.

Tutorials without an image of their own:

```shell
python tools/sync_tutorials.py
ls content/blog/generated | while read name; do [ -f "assets/img/tutorials/$name.svg" ] || echo "$name"; done
```

## Style

- **One idea, shown with things.** An envelope is a message, a cylinder a database, a padlock HTTPS. It should be clear without the title.
- **Different from its neighbours.** The cards of one topic stand next to each other: look at them first.
- **One pink accent** (`PINK`), on the part the article is about. Keep it small: a detail such as a ribbon, a tip or one record, never the largest object or a whole shape in the front. If the main object is what the article is about, make it white or violet, and put the pink on a detail of it. Everything else is violet, white or `INK`. `RED` is only for a failure mark.
- **Flat, with the hard shadow** that `shape()` and `coin()` add. No outlines, no 3D, no photos.
- **No words.** Text is a `bar()`; a single letter or sign is fine.
- **Small and calm.** Two to four objects, at least 80 from the edges of the 1200 x 800 canvas. Only a line or object that comes from outside may run off the edge. Let it start 400 outside the canvas, as the image for shared links is wider.
- **Readable on both backgrounds:** soft violet in light mode, deep violet in dark mode. The background isn't part of the drawing. Watch thin lines in `SOFT` and `PALE`, and shapes in `INK` and `SLAB`.
- **No smiley faces.** An application is an `app()`: a page with lines of text, as in the videos. Some older images still have a face.
- **No logos** of products or companies.

## Steps

1. **Propose** the idea in one sentence, with where the pink goes. For several articles, list them all first.
2. **Draw.** Add an entry to `ARTICLES` in `tools/card_images.py`, with the others of its topic. Build it from the parts in `tools/card_parts.py`: each is drawn around 0,0, and `at(x, y, ..., s=scale, r=degrees)` puts it in place. Add a new part there only if a second image could use it.

   ```python
   "spring-kafka-hello-world": at(280, 400, log(5, last=PINK)) + arrow(20, 400, 190, 400) + arrow(1010, 400, 1180, 400),
   ```

   A topic goes in `REPOS` of the same file instead: one solid symbol with the braces of the logo on it, and a small pink detail.
3. **Make the files:** `python tools/card_images.py`. It draws all images again; `git status` should show only yours as changed.
4. **Measure:** `python tools/check_images.py <name>`. Off by more than 4? Add the two numbers to the `CENTRE` table in `card_images.py`, as `"<name>": (x, y, 1)`, and repeat steps 3 and 4. If it already has an entry, add them to its numbers. The third number is the size. Something that runs off the edge on purpose counts in the measurement: centre the rest by eye.
5. **Look** at `.cache/images.png`, next to two others of the same topic: `check_images.py` takes several names.
6. **Look at it on the site:** `python tools/preview.py`, its card on `/blog/` and its page, in light and dark mode. Restart the preview if the old image still shows.
7. **Make the image for shared links:** `python tools/social_images.py <name>`, once the drawing is final. It writes `assets/img/social/<name>.jpg`. Name every image you changed: without names, it only makes the missing ones.
8. **Show the user,** and open a pull request once they agree. For a new tutorial, its preview link doesn't show the article yet, so show the pages from step 6.
9. **After the merge,** run the failed README check in the pull request of the tutorial again.

## Check

| Check | How |
|---|---|
| Only the intended images changed | `git status assets/img/tutorials` |
| The file has the exact name of the article | the `ls` line under [Inputs](#inputs) no longer prints it |
| Every new or changed drawing has a new image for shared links; without one, a shared link shows the logo | `git status assets/img/social` lists the same names |
| Centred within 4, and at least 80 from the edges | `python tools/check_images.py <name>` |
| One small pink accent, about as much pink as its neighbours, no words, clear at the small size, on both backgrounds | `.cache/images.png` |
| It differs from the other cards of its topic | the topic's tag page, such as `/tags/spring-kafka/` |

## Improve this skill

When the user corrects an image, add the reason to [Style](#style) if it applies to the next one too.
