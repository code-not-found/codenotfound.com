# CodeNotFound site

The source of [codenotfound.com](https://codenotfound.com), built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme.

**The tutorials aren't edited here.** `tools/sync_tutorials.py` generates pages from the READMEs of the tutorial repos in its `REPOS` list: the root README of a repo becomes a page under Topics, and the README of each module an article on the blog. The pages are git-ignored.

An article without code goes in `content/blog/<name>/index.md`. So do the articles of the old blog that have no maintained tutorial repo:

- They keep their original text and dates. Only typos, dead links and wrong facts are corrected.
- An outdated one starts with an `[!IMPORTANT]` note, "This is an older guide". It says for which version, and what to use today.
- Guides of one kind share an image, named in `featureimage`.

The blog shows the newest article first. A new article is dated automatically, on its first commit in the tutorial repo. `tools/published.py` holds the publish dates of the older ones, and can overrule a date. "Updated" is the last commit in the folder of the tutorial that isn't from a bot, such as Dependabot. A topic shows the latest of its tutorials.

The RSS feeds, of the site and of each tag, hold only blog articles (`layouts/_default/rss.xml`).

Readers comment under a blog article through [giscus](https://giscus.app), which keeps the comments in this repo's Discussions, under Announcements. A comment on a preview link lands in the same place as one on the real site.

## Add an article

1. **Open a pull request for the tutorial in its repo,** with its `README.md` and a row in the table of the root README. Don't merge it yet.
2. **Draw its image,** in a pull request here, with the [article-image](.agents/skills/article-image/SKILL.md) skill, and merge that first. The image has the name of the tutorial's folder.
3. **Run the README check of the tutorial again, and merge the tutorial.** [This check](https://github.com/code-not-found/tutorial-checks) blocks the merge while the image, the row or the title is missing, or a link is broken.
4. **The next build puts it on the blog.** The title comes from the README, the description from the table, the date from the first commit, and the tags from `REPOS`.

A new tutorial repo also needs a line in `REPOS`, and an image of its own. A new tag needs a description for search engines in `content/tags/_content.gotmpl`.

## Design

[blowfish.page](https://blowfish.page) is the reference for the look. The theme itself is never edited: `layouts/` and `assets/` override it.

| Choice | Where |
|---|---|
| Violet `#6D4AFF` on greys, dark by default | `assets/css/schemes/codenotfound.css`, `params.toml` |
| Chakra Petch for headings, the system font for text | `layouts/partials/extend-head.html`, `custom.css` |
| Light mode: a light grey page (`#F4F4F7`) with white cards and code, as pure white was too bright | `custom.css` |
| Images: one per topic and article, with one small pink accent (`#FF7D8F`). The background isn't in the drawing, as it's soft violet in light mode and deep violet in dark mode | `tools/card_images.py`, `--band` in `custom.css` |
| The image stands above the title, on a low band, so that the first lines of text show without scrolling | `layouts/partials/hero/background.html`, `custom.css` |
| A shared link shows the drawing on its dark background, as a JPEG: social networks don't accept SVG. Readers never load it | `tools/social_images.py`, `layouts/_partials/_funcs/get-page-images.html` |
| Diagrams load the theme's Mermaid script (940 KB) only when one comes near the screen | `layouts/shortcodes/diagram.html`, `assets/js/diagram.js` |
| Articles take the full width, without a menu on the right | `custom.css`, `showTableOfContents` in `params.toml` |
| Share buttons on the blog articles only: plain links, without scripts of those networks | `sharingLinks` in `content/blog/_index.md` |
| Comments on the blog articles only, before the related articles | `comments` in `content/blog/_index.md`, `layouts/partials/related.html` |
| On the site, an article ends with "leave a comment below"; its README keeps the link to GitHub issues | `ASK` in `tools/sync_tutorials.py` |
| A README says "This tutorial is also on codenotfound.com", with a link; the site leaves that line out | `ALSO` in `tools/sync_tutorials.py` |
| The site is called CodeNotFound, and William Maertens is the author of the articles | `languages.en.toml`, `content/about/index.md`, `heroCaption` in `content/_index.md` |

`custom.css` is in `assets/css/`, and the `.toml` files are in `config/_default/`. Check a change in light and dark mode, and on a phone-size screen (390 px wide).

## Preview

Needs Python and Git, on Windows. The script fetches the theme, and downloads Hugo into `.cache/`.

```shell
python tools/preview.py
```

Then open http://localhost:1313. Add `--local` to read the READMEs from `../<repo>`, to see changes you haven't pushed yet.

The preview can go stale after a sync, or after adding or renaming files. If a page looks wrong, restart it.

## Publish

Cloudflare Workers builds and hosts the site (`wrangler.jsonc`, `tools/build.sh`).

- **A pull request** gets its own preview link, posted as a comment.
- **A merge to `main`** publishes the site.
- **Every day,** `daily-build.yml` rebuilds the site through a Cloudflare deploy hook, to pick up README changes in the tutorial repos. It tests the build on GitHub first: if that fails, GitHub emails `code-not-found`, and the last good version stays online. The log of the run names the problem, such as a broken link in a README. The hook's URL is the `DEPLOY_HOOK_URL` secret. GitHub pauses this schedule after 60 days without activity in this repo.

`static/_headers` keeps the `workers.dev` addresses out of search engines. codenotfound.com can always be indexed.

It also lets browsers keep the CSS, scripts and fonts for a year. That's only safe because Hugo puts a hash of the content in their names (`fingerprint`): don't put a file without one in `css/`, `js/`, `lib/` or `fonts/`.

`static/_redirects` sends the addresses of the old blog to the new pages. **When you rename a tutorial or a topic, change its address there too.**

## Update Blowfish

Dependabot only updates the GitHub Actions. After merging one of its pull requests, start the Daily build workflow by hand, as the pull request doesn't test it.

The theme and Hugo are updated by hand, together, every few months: `layouts/` and `custom.css` override parts of the theme, so an update can build fine and still look wrong.

```shell
git -C themes/blowfish fetch --depth 1 origin tag <version>
git -C themes/blowfish checkout <version>
```

Check that its `config.toml` supports the Hugo version in `.hugo-version`, preview, and commit. In the preview, open an article with a diagram, and switch between light and dark mode. After a Hugo update, check that an article still has its own `og:image`: that comes from a partial that replaces one of Hugo's.
