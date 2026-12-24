#!/usr/bin/env bash
# Builds the site into public/. This is the build command on Cloudflare (Linux).
set -euo pipefail
cd "$(dirname "$0")/.."

version=$(cat .hugo-version)
file=hugo_extended_${version}_linux-amd64.tar.gz
release=https://github.com/gohugoio/hugo/releases/download/v${version}
hugo=$PWD/.cache/hugo-$version-linux
mkdir -p "$hugo"
(
  cd "$hugo"
  curl -sSfLO "$release/$file"
  curl -sSfL "$release/hugo_${version}_checksums.txt" | grep "  $file\$" | sha256sum -c -
  tar -xzf "$file" hugo
)

git submodule update --init --depth 1
python3 tools/sync_tutorials.py
"$hugo/hugo" --minify --panicOnWarning
