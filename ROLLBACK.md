# ROLLBACK — Endovascular Grafts (EVAR/TEVAR) guide
Not yet released; only `/preview/` is published. Preview passes are tagged `preview-passNN` on `master`.
```bash
cd /workspace/endovascular-specs
git subtree split --prefix site preview-pass01 -b rb && git push -f origin rb:gh-pages && git branch -D rb
git checkout preview-pass01 -- site && git commit -qm "Rollback site to pass01"   # so the next publish doesn't re-push the bad build
```
After the first release, `stable` will mark the last known-good live state (and `live-stable` the gh-pages commit).
Verify: open https://jeffmcd83.github.io/endovascular-compare/preview/ (refresh once) and check the pass label in the header.
