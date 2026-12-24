# CodeNotFound site

The source of [codenotfound.com](https://codenotfound.com), built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme.

**The tutorials aren't edited here.** `tools/sync_tutorials.py` generates their pages from the READMEs of the tutorial repos in its `REPOS` list. The pages are git-ignored.

## Preview

Needs Python and Git, on Windows. Hugo is downloaded into `.cache/`.

```shell
git config core.autocrlf false
git submodule update --init
python tools/preview.py
```

Then open http://localhost:1313. Add `--local` to read the READMEs from `../<repo>`, to see changes you haven't pushed yet.

If the build stops at `release-version.html`, the theme was checked out with Windows line endings: run `git -C themes/blowfish config core.autocrlf false`, delete the theme's files, and run `git -C themes/blowfish checkout -- .`.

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
