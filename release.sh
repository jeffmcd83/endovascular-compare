#!/bin/bash
# usage: release.sh TAG  — copy current site/preview build to site/ root (live). RUN ONLY WITH JEFF'S APPROVAL.
# Does not push. After it passes: commit, tag stable + vX, subtree-push gh-pages (see HANDOFF.md "Go-live").
set -e; cd /workspace/endovascular-specs; T=$1; [ -n "$T" ] || { echo "usage: release.sh TAG"; exit 1; }
rm -rf site/data site/index.html site/codes.html site/pieces.html site/sw.js site/favicon.svg site/manifest.webmanifest
cp -r site/preview/data site/preview/index.html site/preview/codes.html site/preview/pieces.html site/preview/sw.js site/preview/favicon.svg site/preview/manifest.webmanifest site/
sed -i "s/const P='ev-preview-',C=P+'\([0-9a-f]*\)'/const P='ev-live-',C=P+'\1-$T'/" site/sw.js
sed -i "s/Preview · pass /$T · pass /g; s/'Preview · pass '/'$T · pass '/; s#<div class=\"banner\">Preview build, not yet released. #<div class=\"banner\">#" site/index.html site/codes.html site/pieces.html
# Guides menu: on release this guide's own link points at the root URL
sed -i "s#https://jeffmcd83.github.io/endovascular-compare/preview/\" aria-current#https://jeffmcd83.github.io/endovascular-compare/\" aria-current#" site/index.html site/codes.html site/pieces.html
python3 tools/site_gate.py site "" codes.html pieces.html preview/ || { echo "ABORT: deploy gate failed on root build — do not push; restore with: git checkout -- site"; exit 1; }
