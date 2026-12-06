#!/bin/bash
# usage: publish.sh NN   — build preview pass NN, gate it, push to origin (Cloudflare auto-deploys). Root is NOT touched.
set -e; cd /workspace/endovascular-specs; P=$1; [ -n "$P" ] || { echo "usage: publish.sh NN"; exit 1; }
SITE_URL=https://endovascular.cardiocrossreference.com/
sed -i "s/^PASS='[0-9a-z]*'/PASS='$P'/" app/build.py; python3 app/build.py
# Deploy gate: page errors / empty render / bad data / crash => stop here, nothing committed or pushed
python3 tools/site_gate.py site preview/ preview/codes.html preview/pieces.html || { echo "ABORT: deploy gate failed — nothing pushed"; exit 1; }
git add -A; NP=$(git diff --cached --name-only --diff-filter=A | grep -E '\.png$' || true); [ -n "$NP" ] && { echo "ABORT: PNGs staged (screenshots must not be committed):"; echo "$NP"; git reset -q; exit 1; }
git commit -qm "Pass $P"; git tag preview-pass$P; git push -q origin master preview-pass$P
git subtree split --prefix site -b g2 -q; git push -q -f origin g2:gh-pages; git branch -D g2 -q
for i in $(seq 1 60); do curl -s "${SITE_URL}preview/data/core.json?x=$RANDOM" | grep -q "\"pass\":\"$P\"" && echo live && break; sleep 10; done
python3 tools/tui.py ${SITE_URL}preview/
python3 tools/fill.py
