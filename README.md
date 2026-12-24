# CodeNotFound site

The source of [codenotfound.com](https://codenotfound.com), built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme.

**The tutorials aren't edited here.** `tools/sync_tutorials.py` generates pages from the READMEs of the tutorial repos in its `REPOS` list: the root README of a repo becomes a page under Topics, and the README of each module an article on the blog. The pages are git-ignored.

An article without code goes in `content/blog/<name>/index.md`. `tools/card_images.py` draws the card images: one per repo and one per article. A new article uses the image of its repo until it gets its own there.

The blog shows the newest article first. A new article is dated automatically, on its first commit in the tutorial repo. `tools/published.py` holds the publish dates of the older ones, and can overrule a date.

Readers comment under a blog article through [giscus](https://giscus.app), which keeps the comments in this repo's Discussions, under Announcements. A comment on a preview link lands in the same place as one on the real site.

## Preview

Needs Python and Git, on Windows. The script fetches the theme, and downloads Hugo into `.cache/`.

```shell
python tools/preview.py
```

Then open http://localhost:1313. Add `--local` to read the READMEs from `../<repo>`, to see changes you haven't pushed yet.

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
