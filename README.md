# CodeNotFound site

The source of [codenotfound.com](https://codenotfound.com), built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme.

**The tutorials aren't edited here.** `tools/sync_tutorials.py` generates pages from the READMEs of the tutorial repos in its `REPOS` list: the root README of a repo becomes a page under Topics, and the README of each module an article on the blog. The pages are git-ignored.

An article without code goes in `content/blog/<name>/index.md`.

The blog shows the newest article first. A new article is dated automatically, on its first commit in the tutorial repo. `tools/published.py` holds the publish dates of the older ones, and can overrule a date.

Readers comment under a blog article through [giscus](https://giscus.app), which keeps the comments in this repo's Discussions, under Announcements. A comment on a preview link lands in the same place as one on the real site.

## Add an article

1. **Merge the tutorial in its repo,** with its `README.md` and a row in the table of the root README. Without that row, the build of the site stops with an error.
2. **The next build puts it on the blog.** The title comes from the README, the description from the table, the date from the first commit, and the tags from `REPOS`.
3. **Draw its image,** in a pull request here, with the [article-image](.agents/skills/article-image/SKILL.md) skill. Until then it uses the image of its repo.

A new tutorial repo also needs a line in `REPOS`, and an image of its own.

## Design

[blowfish.page](https://blowfish.page) is the reference for the look. The theme itself is never edited: `layouts/` and `assets/` override it.

| Choice | Where |
|---|---|
| Violet `#6D4AFF` on greys, dark by default | `assets/css/schemes/codenotfound.css`, `params.toml` |
| Chakra Petch for headings, the system font for text | `layouts/partials/extend-head.html`, `custom.css` |
| Light mode: a light grey page (`#F4F4F7`) with white cards and code, as pure white was too bright | `custom.css` |
| Images: one per topic and article, with one pink accent (`#FF7D8F`). The background isn't in the drawing, as it's soft violet in light mode and deep violet in dark mode | `tools/card_images.py`, `--band` in `custom.css` |
| The image stands above the title, on a low band, so that the first lines of text show without scrolling | `layouts/partials/hero/background.html`, `custom.css` |
| Articles take the full width, without a menu on the right | `custom.css`, `showTableOfContents` in `params.toml` |
| Comments on the blog articles only, before the related articles | `comments` in `content/blog/_index.md`, `layouts/partials/related.html` |
| On the site, an article ends with "leave a comment below"; its README keeps the link to GitHub issues | `ASK` in `tools/sync_tutorials.py` |
| Signed CodeNotFound, without a personal name | `languages.en.toml`, `content/about/index.md` |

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
- **Every day,** `daily-build.yml` rebuilds the site through a Cloudflare deploy hook, to pick up README changes in the tutorial repos. The hook's URL is the `DEPLOY_HOOK_URL` secret. GitHub pauses this schedule after 60 days without activity in this repo.

`static/_headers` keeps the `workers.dev` addresses out of search engines. codenotfound.com can always be indexed.

## Update Blowfish

```shell
git -C themes/blowfish fetch --depth 1 origin tag <version>
git -C themes/blowfish checkout <version>
```

Check that its `config.toml` supports the Hugo version in `.hugo-version`, preview, and commit.
