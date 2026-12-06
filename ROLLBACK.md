# ROLLBACK — Endovascular Grafts (EVAR/TEVAR) guide
Live is tagged `v1.1` / `stable` on `master` (and `live-stable` on `gh-pages`). Preview passes are tagged `preview-passNN` on `master`.
```bash
cd /workspace/endovascular-specs
git subtree split --prefix site preview-pass01 -b rb && git push -f origin rb:gh-pages && git branch -D rb
git checkout preview-pass01 -- site && git commit -qm "Rollback site to pass01"   # so the next publish doesn't re-push the bad build
```
After the first release, `stable` will mark the last known-good live state (and `live-stable` the gh-pages commit).
Verify: open https://endovascular.cardiocrossreference.com (and /preview/ if rolling back a preview) and refresh once; check the pass label in the header.
