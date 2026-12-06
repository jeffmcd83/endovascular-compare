#!/bin/bash
# usage: release.sh TAG  — copy current site/preview build to site/ root (live). RUN ONLY WITH JEFF'S APPROVAL.
# One command: copy preview -> root, gate it, commit, tag TAG + stable, push main + master (Cloudflare auto-deploys). Leave gh-pages in place.
# Cross-guide and self URLs must use the short slugs (ep, ci, sh, evar) — never github.io or the long names.
set -e; cd /workspace/endovascular-specs; T=$1; [ -n "$T" ] || { echo "usage: release.sh TAG"; exit 1; }
rm -rf site/data site/index.html site/codes.html site/pieces.html site/sw.js site/favicon.svg site/manifest.webmanifest
cp -r site/preview/data site/preview/index.html site/preview/codes.html site/preview/pieces.html site/preview/sw.js site/preview/favicon.svg site/preview/manifest.webmanifest site/
sed -i "s/const P='ev-preview-',C=P+'\([0-9a-f]*\)'/const P='ev-live-',C=P+'\1-$T'/" site/sw.js
sed -i "s/Preview · pass /$T · pass /g; s/'Preview · pass '/'$T · pass '/; s#<div class=\"banner\">Preview build, not yet released. #<div class=\"banner\">#" site/index.html site/codes.html site/pieces.html
# Guides menu self-link, canonical, and og:url: preview path → domain root (homepage has no trailing slash)
sed -i "s#https://evar.cardiocrossreference.com/preview/#https://evar.cardiocrossreference.com/#g" site/index.html site/codes.html site/pieces.html
sed -i 's#https://evar.cardiocrossreference.com/"#https://evar.cardiocrossreference.com"#g' site/index.html site/codes.html site/pieces.html
sed -i 's#"start_url":"/preview/"#"start_url":"/"#; s#"scope":"/preview/"#"scope":"/"#' site/manifest.webmanifest
python3 tools/site_gate.py site "" codes.html pieces.html preview/ || { echo "ABORT: deploy gate failed on root build — do not push; restore with: git checkout -- site"; exit 1; }
python3 tools/view_gate.py site "" || { echo "ABORT: view gate failed on root build — do not push; restore with: git checkout -- site"; exit 1; }
git add -A site; git commit -qm "Release $T"; git tag "$T"; git tag -f stable
git push -q origin HEAD:main HEAD:master "$T"; git push -q -f origin stable
echo "Released $T at $(git rev-parse --short HEAD) — verify https://evar.cardiocrossreference.com after the Workers build"
