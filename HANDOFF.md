# HANDOFF — Endovascular Grafts (EVAR/TEVAR) guide
Live: https://evar.cardiocrossreference.com  ·  Preview: https://evar.cardiocrossreference.com/preview/  ·  Written 2026-12-01 (domain updated 2026-12-06)

## STANDING DEPLOYMENT RULE (Jeff, 2026-12-07)

> STANDING DEPLOYMENT RULE (ALL 5 REPOS: crm, ep, coronary, structural, endovascular):
> - Never push or merge changes directly to `main` (live) unless I explicitly say "push live" or "merge to main" in that turn.
> - Always stage code, rule, and data updates on a feature branch or `/preview/` first, summarize the exact changes and row counts, and wait for my explicit go-ahead before deploying to production.
> - Record this rule in `HANDOFF.md` across all five repositories.

- This rule wins over any older note in this file or in release scripts that allows going live without Jeff's explicit "push live" / "merge to main".

## How it's built
- **Verified data:** `verified/products.json` (44 products, per-field source URLs), `verified/codes.json` (CMS files), `verified/pieces_per_case.json`, `verified/sources.md`.
  Research workspace with raw FDA SSEDs/GUDID dumps: `/workspace/endovascular-compare-data/` (not in this repo; backed up to the private backup repo).
  `scripts/` regenerates the verified JSON (`cat p0_sources.py p1_mdt_gore.py p2_cook_elx.py p3_other.py p9_write.py > build_products.py`, run from the data dir).
- **Build:** `python3 app/build.py` writes `site/preview/` (`index.html`, `codes.html`, `pieces.html`, `data/core.json|codes.json|pieces.json`, `sw.js`, `manifest.webmanifest`, `favicon.svg`).
  `app/status.py` = status label + guide category per product (labels restate verified facts only).
- **Guides menu:** baked in at build time from `/workspace/guides.json` + `guides.self.json`; this guide is appended as `li.cur`. The shared registry is not edited by the build.
- **Hosting:** Cloudflare Workers & Pages at https://evar.cardiocrossreference.com (domain root). Each push to the default branch (`master`) auto-deploys. The built site lives in `site/` (root = released v1.1, `site/preview/` = preview). Cross-guide links always use the short cardiocrossreference.com slugs (ep, ci, sh, evar) in `/workspace/guides.json` — never github.io or the long names. The `gh-pages` branch is left in place but is not the primary host.

## Publishing
- `./publish.sh NN` — build pass NN → `tools/site_gate.py` (Chrome: no JS errors, rows render desktop+mobile, data JSON valid, manifest valid, SW registers) → commit → tag `preview-passNN` → push master + gh-pages → wait for live `core.json` → `tools/tui.py` on the live preview → `tools/fill.py`. Gate failure ⇒ nothing committed or pushed.
- `./release.sh TAG` — promote preview to root. **Only with Jeff's approval.** See Go-live below.

## Go-live (needs Jeff's approval)
1. `./release.sh v1.0` (gate must pass), then `git add -A && git commit -m "Release v1.0" && git tag v1.0 && git tag -f stable && git push origin master v1.0 && git push -f origin stable`, then `git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2`; tag the gh-pages commit `live-stable`.
2. Register in `/workspace/guides.json`: append `{"id":"endovascular","title":"Endovascular Grafts (EVAR/TEVAR)","url":"https://evar.cardiocrossreference.com","status":"live"}`; set `guides.self.json` status to `live`.
3. Rebuild + republish every other guide so their menus list this one (coronary `publish.sh`, structural `publish.sh`, EP `publish.sh`, CRM build), each through its own gate; rebuild this guide too.
4. Run `bash /workspace/backup_guides.sh`.

## Data rules
See STANDING_DECISIONS.md. Official sources naming the exact model only; blank = not verified; no pricing or contract terms.

## Source-link notes
- FDA PMA database pages (`cfpma/pma.cfm?id=…`) return HTTP 400 to automated fetchers (bot protection), but they open normally in a browser. The URL format is the FDA's own. SSED PDFs (`cdrh_docs/…`) fetch fine.
- openFDA UDI links for brands containing ®/™ were switched to AccessGUDID search pages (openFDA rejects those exact-match queries). The INCRAFT openFDA link intentionally returns "No matches found" (HTTP 404), which is the evidence for "no GUDID records".
- PubMed and jvascsurg.org may answer 203/403 to bots; they work in a browser.

## 2026-12-06 — preview pass 06: CRM Compare table model (NOT released; awaiting Jeff)
- View dropdown `#view` "Table view / Compact view / Stacked view" (CRM order). Default Compact <600px, Table otherwise; a user pick is kept in the hash (`&v=t|c|s`; legacy `dsk/cmp/stk` accepted). Old modes map Desktop→Table, Compact→Compact, Stacked→Stacked.
- One integrated table (`.wrap#cmp`, overflow-x auto): sticky Attribute column (180px desktop, 120px phone table, 110px phone compact) with Expand all / Collapse all; one column per vendor in the category. Each column header has the product dropdown, Clear ✕, Quick info (status, PMA, configuration — restated verified values only) and Family ▸ (drawer: that supplier's other products, swap/open in comparison).
- The 2-column manufacturer selector grid (#pk) is removed; selection lives in the column headers. Compact view adds column dots and the floating model-name bar (after the header scrolls off).
- tools/view_gate.py tests all three views at 390/1280 (no page sideways scroll, sticky attr, columns ≥165px, hash, expand/collapse, family, clear, every product reachable, search, decoder, mini bar). publish.sh and release.sh run it.
- Promote (only with Jeff's OK): `./release.sh v1.2` (copies preview→root, gates, commits, tags v1.2 + stable, pushes main + master). Promotion would also update root core.json pass/built metadata to the preview pass; row values are identical to v1.1.

## 2026-12-07 pass 07 — attribute gap audit (preview only, NOT released)
- Gap report: verified/gap_report_2026-12-07.md/.csv (generated by `tools/gap_report.py BEFORE.json AFTER.json OUT_PREFIX`; before snapshot = pass 06 data). Counts only attributes that apply to each subcategory (matrix in the report).
- Fills: `scripts/p10_pass07.py` (idempotent patch over verified/products.json) — AFX2, Vela, ALTO neck, Excluder C3 component sizes+Fr (Gore 24VS4003), TAMBE, Zenith Flex (Cook IFU T_ZAAAF_REV5), Zenith Dissection, ZBIS, Alpha Thoracic, TX2/ZFEN/INCRAFT partials, Spiral-Z + Renu converter (Cook US pages), RelayPro S002, Thoraflex, AMDS (FDA-hosted IFU), NEXUS fixation.
- Still blank by design: Artivion E-family (mirrors only), Zenith Alpha AAA / t-Branch, Ovation iX (SSED names "Ovation"), Endurant limbs/extensions (needs Medtronic IFU), CTAG/TBE fixation, Aorfix main body lengths, ZFEN lengths (text layer garbled), catalog prefixes/GUDID where none exist. FDA supplement SSEDs (P040002 S060/S070/S072, P200045 S012/S016/S018, P020018 S003...) 404 on accessdata.
- Release to root only with Jeff's approval (`./release.sh vX.Y`). Root is still v1.2 / pass 06.

## 2026-12-07 v1.3 release
- Jeff approved "Yes push live" (pt16u). `./release.sh v1.3` promoted preview pass 07 -> root. Release commit 7b12ecd, tags v1.3 + stable; main = master.
- Research-needed list for Jeff: verified/research_needed_2026-12-07.md/.html (31 product items; 122 blank cells).

## 2026-12-07 v1.4 — Cross-guide layout + legal footer, top banner removed (Jeff, UI only; data = pass 07 unchanged)
- Release commit 5c026eb (tags v1.4 + stable); source commit d80d2b0.
- The top info banner ("Every value links to an official source (FDA PMA/SSED, AccessGUDID…)") is removed from `app/template.html`, and the similar banner from `app/subpage.html` (Codes, Pieces per case). Source links in each cell are unchanged. (release.sh's banner sed is now a no-op.)
- **Shared block** `<!-- XG-SHARED:BEGIN v1 (2026-12-07) … XG-SHARED:END -->` is byte-identical in all five guides (CRM, EP, Coronary, Structural Heart, Endovascular). It holds: full-width layout CSS (`main` width/max-width 100%, page padding 14px, 6px at ≤700px; `body{overflow-x:hidden}`; table wrapper `.xg-tw` overflow-x auto; sticky first Attribute column; device columns min-width 240px), the legal footer ("Catalog Verified: December 2026", Terms of Use, Privacy Policy, © line, Disclaimer), and the Terms of Use / Privacy Policy `<dialog>` modals (Esc, Close button, focus returns to the link, `#terms` / `#privacy` deep links). Edit it in all five repos together (master copy: `/workspace/xguide-layout/shared/xg_shared.html`, re-inject with `/workspace/xguide-layout/reinject.py`).
- **`FEATURES.altViews:false`** = one full-width Table view only: the View dropdown is hidden and Compact/Stacked are not reachable (old `&v=c|s` links fall back to Table); all Compact/Stacked code is kept. Flip to `true` in the source template, rebuild, release to restore the dropdown and the old phone default (Compact <600px).
- No device data, dropdown options or filter logic changed.
- Endovascular: flag `var FEATURES={altViews:false};` in the first `<script>` right after `<body>` in `app/template.html` (line 72), so the early body-class script and the main script both honor it. Wrapper `.wrap.xg-tw#cmp`. New `<footer class="xg-ft">` (this guide had none) on the comparison page and both subpages. `tools/view_gate.py` is flag-aware: with altViews off it checks Table only (240px columns, #view hidden, old `#v=s` links fall back to Table); with altViews on it runs the original three-view checks.
- Rollback to v1.3: `git checkout v1.3 -- site app tools/view_gate.py && git commit -qm "Rollback to v1.3" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable`.

## 2026-12-07 — Privacy Policy wording softened (Jeff: "Yes soften.")
- Shared block (all five guides, identical) Privacy Policy updated to be accurate today: the sites currently have no accounts or logins and collect no personal data, set no cookies, and use only privacy-friendly, cookie-free performance analytics (Cloudflare Web Analytics). Future accounts/team access would collect only minimal account/subscription data (e.g. email). Unchanged: no patient PHI/HIPAA data; does not sell personal information. Terms of Use and footer text unchanged.
- Source of the block: `/workspace/xguide-layout/shared/xg_shared.html` → `python3 /workspace/xguide-layout/reinject.py`. Previous block backup: `/workspace/xguide-layout/shared/xg_shared.pre-softprivacy.html`.

- Rollback (privacy wording) to v1.4: `git checkout v1.4 -- site app tools/view_gate.py && git commit -qm "Rollback to v1.4" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable`.

## 2026-12-16 pass 08 — fill pass from Jeff's 2026-12-15 Drive upload (feature branch `preview-pass08`, NOT released)
- Sources: shared library `/workspace/cardio-sources` commit f8b7a58 (14 new Endovascular PDFs). Patch: `scripts/p11_pass08.py` (idempotent, over verified/products.json). Preview built with PASS='08'; root (v1.5, pass 07 data) untouched.
- Fills (21 applicable cells, all US): Endurant II AUI fixation + materials; Endurant II/IIs limbs and Endurant II iliac extensions iliac diameter + materials; Endurant II aortic extensions neck/aortic diameter, fixation, materials (Medtronic Endurant II/IIs IFU M052195T001 AC, 2026-06-04, pp. 6-8); ZFEN lengths (Cook IFU-FU-V005 p. 33, = IFU-FU/3 p. 26); ALTO length 80 mm (ALTO QRG MM2534-ALL Rev 01 pp. 24, 26); Ovation iX indication, neck diameter, neck angulation, iliac anatomy, length, fixation, materials (Ovation iX US IFU 810-0017-01-01 Rev C, 2020, pp. 3, 6-7, 24); Ovation iX iliac limbs/extensions iliac anatomy, materials (same IFU) and catalog prefixes TV-IL/TV-EX (ALTO QRG US model numbers pp. 26-29).
- Note updates: Endurant II aortic extensions note now states ETCF = 49 mm and ETTF = 70 mm covered length (Medtronic U.S. Aortic product catalog 2024, p. 9). Ovation iX display note (app/status.py) updated.
- Citation fix: Gore Endovascular Aortic Configurations cited as 24VS4003-EN; the PDF prints 26VS4003-EN03 (October 2026). Fixed in 2 source titles + 1 value string, and in scripts/p10_pass07.py.
- No existing device value was contradicted by the new documents; no corrections.
- Not used: original Endurant IFU M720548B001 Rev AB (names "Endurant", not Endurant II/IIs); 2017 Endurant II/IIs IFU (older revision); clinical update and rupture-ready one-pager (no component specs); Ovation iX OUS brochure and ALTO/Ovation iX OUS sizing list (OUS-only, US devices); Renu slide deck (no region marking; would be sole source). ZBIS IFU does not state a fixation mechanism (barbs appear only in generic adverse-event lists) — left blank.
- Still blank: limbs/extensions/cuffs indication (IFU indications name only the bifurcated and AUI stent grafts); Ovation iX neck length (not stated); ZBIS fixation; others unchanged.
- Gap counts (tools/gap_report.py): blanks 122 -> 101 of 514 applicable; US-marketed 71 -> 50. Report: verified/gap_report_pass08.md/.csv.
- Gates (local): site_gate PASSED, view_gate PASSED.
- Deploy: branch only. Do NOT push/merge to main or master until Jeff says "push live" in this bot's own chat.

## 2026-12-16 v1.6 release (pass 08)
- Jeff approved in this bot's chat: "Live push" (pt19u). The release request named "v1.4", but v1.4 and v1.5 already exist (v1.5 was live), so this release is **v1.6** to keep tags sequential.
- `master` fast-forwarded to preview-pass08 (27ed4f2), then `./release.sh v1.6` promoted preview pass 08 to root (site + view gates passed). Release commit e71634c, tags v1.6 + stable; main = master. gh-pages untouched.
- Rollback to v1.5: `git checkout v1.5 -- site && git commit -qm "Rollback to v1.5" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable`.

## 2026-12-21 pass 09 — fill pass from Jeff's 2026-12-20 Drive upload (feature branch `preview-pass09`, NOT released)
- Sources: 27 staged Endovascular PDFs under `/workspace/drive-staging-2026-12-21/endovascular/` (2 Structural Heart files ignored). Patch: `scripts/p12_pass09.py` (idempotent, over `verified/products.json`). Preview built with `PASS='09'`; root (v1.6, pass 08 data) untouched.
- Fills (20 applicable cells total: 5 US-marketed Cook Medical, 15 non-US Artivion/JOTEC):
  - **Cook Medical (US, 5 cells):** `cook-zenith-renu` aortic diameter 18–32 mm (preexisting graft <=34 mm) from US Cook Medical Incorporated planning worksheet `AI-BM-RSZPW-EN-201111` (2011, p. 1; Bloomington, IN USA footer despite `_Int_` filename) and FDA PMA `P020018` (2005/2007) from `2024_Clinical_Update_for_Zenith_Flex_AAA` (p. 1); `cook-zenith-spiral-z` materials (continuous nitinol spiral external stent) and FDA PMA `P020018` (2011) from `2024_Clinical_Update_for_Zenith_Flex_AAA` (p. 1); `cook-zenith-aaa-legs` materials (individual stainless steel external stents for Zenith Flex Iliac Leg Graft) from `2024_Clinical_Update_for_Zenith_Flex_AAA` (p. 1).
  - **Artivion / JOTEC (non-US, 15 cells):** `art-etegra` diameters, lengths, delivery profile 16/18/20 Fr (`JT-RS-0930200-EN V02`, 02/2024, p. 2); `art-eliac` diameters, lengths, delivery profile 18 Fr (`JT-RS-0720200-EN V02`, 02/2024, p. 2; side branch 8 mm from `Brochure-E-tegra.pdf`, p. 2); `art-enside` landing-zone length 30 mm, proximal/distal aortic diameters 27–34 / 21–27 mm (`JT-BR-0650200-EN V03`, 05/2022, p. 5/5 = compiled brochure p. 22), diameters, length 222 mm, delivery OD 8.2 mm (`JT-SI-0650200-EN V05`, 11/2025, p. 3 & brochure p. 22); `art-evita-open-neo` diameters, lengths (`JT-RS-0950200-EN V03`, 06/2024, p. 2); `art-extra-design` diameters, covered length 105–235 mm (`JT-MBR-1000200-EN V01`, 12/2023, pp. 2/6 & 6/6 = compiled brochure pp. 24, 26).
- No existing device values were contradicted by the new documents; no corrections.
- Not used / yielded no fills: Medtronic Sentrant Introducer Sheath IFU (`M057826T001DOC1_RevAA`, not in guide); `Renu and Ancillary Products FDA Approval Letter.pdf` (scanned, visually inspected: Dec 14, 2011 `P020018/S41` letter names only "Zenith Flex AAA Endovascular Graft System" / ancillary delivery systems, never names Renu); `Alpha Thoracic FDA Approval Letter.pdf` (2015 tracking order for `P140016`, confirms existing PMA) and `ZFEN FDA Approval Letter.pdf` (2012 `P020018/S40` wording correction, confirms existing PMA); Cook clinical updates for ZTA (2023) & ZFEN (2024), Cook worksheets/order forms/patient guide (`AI-BPH-FXSZPSW`, `AI-BUSF-FENSZDOF`, `AI-D37284`, `AI-D54567`, `AI-WF230176`, `CMI-Q45605`) — target products already filled or no open-gap specs; Artivion implantation posters & interactive sizing sheets (`Implantation Poster_E-tegra`, `Sizing-Sheet_E-tegra_Interactive`, `Sizing Sheet_Aorto-Iliac`, `EMEA_E-nside_QRT_Implantation Poster_2026_EXT`, `E_vita Open Neo_Aneurysm/Dissection_interactive`, `E_vita Open Neo_Implantation_Poster`) — duplicate sizes or procedural steps only.
- Gap counts (`tools/gap_report.py`): overall blanks 101 -> 81 of 514 applicable (80.4% -> 84.2%); US-marketed 50 -> 45 of 441 (88.7% -> 89.8%); non-US 51 -> 36 of 73 (30.1% -> 50.7%). Report: `verified/gap_report_pass09.md/.csv`.
- Gates (local): `site_gate` PASSED, `view_gate` PASSED.
- Deploy: branch `preview-pass09` only. Do NOT push/merge to `main` or `master` until Jeff says "push live" in this bot's own chat.

## 2026-12-21 v1.7 release (pass 09)
- Jeff approved in this bot's chat: "Push" (pt21u). `master` fast-forwarded to preview-pass09 (e015249), then `./release.sh v1.7` promoted preview pass 09 to root (site + view gates passed). Release commit 4effa8c, tags v1.7 + stable; main = master. gh-pages untouched.
- Rollback to v1.6: `git checkout v1.6 -- site && git commit -qm "Rollback to v1.6" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable`.


## 2026-12-23 pass 10 — US commercial blank-fill check (feature branch `preview-pass10`, NOT released)
- Requested by Jeff in this bot's chat: "Do more blank fill checks against usa devices that are available commercially" (pt22u). Scope: the 45 US-marketed blanks left after pass 09. Patch: `scripts/p13_pass10.py` (idempotent, over `verified/products.json`). Preview built with `PASS='10'`; root (v1.7, pass 09 data) untouched.
- Fills (25 applicable cells, all US-marketed; no existing values changed):
  - `cook-zenith-aaa-legs` iliac/access anatomy, diameters, lengths, introducer Fr: Cook Zenith Flex IFU T_ZAAAF_REV5 (ifu.cookmedical.com; IFU covers "main body and iliac legs"), p. 31 Table 10.5.2 + Anatomical Requirements. Values labelled as Zenith Flex Iliac Leg Graft.
  - `cook-zenith-aaa-legs` GUDID: brand "Zenith", 70 DIs (TFLE/ESLE/ESC/ZIP descriptions), 70 in distribution.
  - `cook-zenith-renu` neck/sealing length, neck angulation, fixation, materials: Cook Zenith Renu IFU T_RAAAZ_REV3 (ifu.cookmedical.com, US), p. 18.
  - `mdt-endurant-ii-aui` / `-limb` / `-iliac-ext` / `-aortic-ext` GUDID: brand "Endurant® II" component records (ETUF 10/10; ETLW 102, 74 in distribution; ETEW 10/10; ETCF+ETTF 20/20).
  - `elx-vela` neck/aortic diameter 18-32: Endologix AFX2 QRG MM2612-ALL Rev 02 p. 17 and AFX2 spec sheet MM1111-ALL Rev 04 p. 1 (VELA selection tables).
  - `elx-ovation-ix` catalog prefix TV-AB; `ta-treo` 28-B2/28-C2/28-L2/28-S2; `ta-relaypro` 28-M4/28-N4; `ta-relayplus` 28-M32/28-M33/28-M34 (GUDID catalog numbers).
  - `ta-thoraflex` catalog prefixes THA/THP + GUDID 120/120; `art-amds` catalog prefix AMDS + GUDID 6/6 (live openFDA GUDID 2026-12-23).
  - `endospan-nexus` diameters, lengths: FDA labeling P250033D (NEXUS IFU), pp. 7-8 Tables 3-5.
  - `lombard-aorfix` main body lengths 81, 96, 111, 128, 142 mm: FDA SSED P110032 p. 5.
- Gap counts: overall blanks 81 -> 56 of 514 (84.2% -> 89.1%); US-marketed 45 -> 20 of 441 (89.8% -> 95.5%); non-US unchanged 36 of 73.
- Still blank (US, 20): Endurant II limb/iliac ext/aortic ext indication (IFU indications name only bifurcated and AUI); Endurant II aortic ext neck length & angulation (not stated for the cuff); CTAG, TBE, ZBIS fixation (sources describe stent design, not fixation features); Zenith AAA legs indication (no official US page for the TFLE legs; ancillary pages cover ESBE/ESC); Vela indication, neck length, neck angulation (US indication text names the AFX2 System), materials, catalog prefixes (GUDID has model numbers only); Ovation iX min neck length (not stated in IFU); Ovation iX iliac indication; INCRAFT catalog prefixes + GUDID (no GUDID records); NEXUS catalog prefixes (GUDID model M-A-ES-xxxx vs IFU example catalogue numbers AC-/A-B/D-); Aorfix catalog prefixes (GUDID has model numbers only).
- Gates (local): site_gate PASSED, view_gate PASSED.
- Deploy: branch `preview-pass10` only. Do NOT push/merge to `main` or `master` until Jeff says "push live" in this bot's own chat.

## 2026-12-23 v1.8 release (pass 10)
- Jeff approved in this bot's chat: "Push live" (pt23u). `master` fast-forwarded to preview-pass10 (92cf1d8), then `./release.sh v1.8` promoted preview pass 10 to root (site + view gates passed). Release commit 4c451cc, tags v1.8 + stable; main = master. gh-pages untouched.
- Rollback to v1.7: `git checkout v1.7 -- site && git commit -qm "Rollback to v1.7" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable` (v1.7 release commit 4effa8c).

## 2026-12-24 pass 11 — FDA Recalls row + 3 approved updates (feature branch `preview-pass11`)
- Jeff approved in this bot's chat (2026-12-24): recalls "1 yes should be included" (t26u), "Make it like other guides for recalls the. Push live ." (t29u); Zenith AAA legs indication "2 yes" (t27u); Ovation iX / Aorfix "3 yes if already confirmed" (t28u).
- **Recalls (same pattern as Structural Heart / Coronary Compare):** new `verified/recalls.json` (built by `scripts/p14_pass11_recalls.py` from openFDA device/recall, class from device/enforcement), written by `app/build.py` to `site/preview/data/recalls.json`; `release.sh` copies `site/preview/data` so it is promoted to `site/data/recalls.json`. Keyed by product name; each entry = [Z-number, initiation date, "Class N · status" (status alone when FDA lists no class), FDA reason, affected catalogs/components, openFDA source URL]. Products with no matched recall have `[]` and show "0 matched".
  - New "Safety" section with a "Recalls" row (`.rc` styling copied from the other guides); recall count also shown in the column Quick info. Nothing removed.
  - 139 row entries, 132 unique FDA recall records, 20 of 44 products. Mapping is explicit per Z-number/component by the model name or catalog prefix in the FDA record.
  - Not mapped (different model named): original GORE TAG (Z-1236-06, Z-1237-06; not Conformable), original Zenith AAA bifurcated main body TFB and rupture main body (2004), Powerlink, AFX (not AFX2), AFX/AFX2 proximal/limb extensions (not named Vela), Ovation Prime, Ovation fill polymer kit, original Endurant tube (ENTF), Zenith Alpha Spiral-Z (ZISL), introducers.
  - 2011 Zenith Flex iliac-leg recalls (named "Zenith Flex AAA Endovascular Graft Iliac Leg", TFLE) are on the Zenith Flex row; 2004 "Zenith AAA Iliac leg graft" TFLE recalls are on the Zenith AAA legs row.
- **Zenith AAA legs indication** filled from Cook US IFU T_EAAAZ_REV2 p. 20 section 2 (https://ifu.cookmedical.com/data/IFU_PDF/T_EAAAZ_REV2.PDF).
- **Ovation iX** aortic body: discontinued in the US Oct 31, 2020 per Endologix 2025 Annual Clinical Update (Oct 3, 2025); GUDID still lists 5/5 in distribution. Iliac limb row unchanged (still sold with Alto).
- **Aorfix**: "not available for use in the USA" per Lombard Medical Aorfix page; PMA P110032 kept.
- Gap counts: overall blanks 56 -> 55 of 514 (89.1% -> 89.3%); US-marketed 20 -> 19 of 441 (95.5% -> 95.7%); non-US unchanged 36 of 73.
- Gates (preview): site_gate PASSED, view_gate PASSED; recalls render in Table/Compact/Stacked at 390/1280 with no console errors or 404s.

## 2026-12-24 v1.9 release (pass 11)
- Jeff approved in this bot's chat: "Make it like other guides for recalls the. Push live ." (t29u), after "2 yes" (t27u) and "3 yes if already confirmed" (t28u).
- `master` fast-forwarded to preview-pass11 (99c3937), then `./release.sh v1.9` promoted preview pass 11 to root (site + view gates passed on root). Release commit 10aa753, tags v1.9 + stable; main = master. gh-pages untouched (1974e07).
- Live check (2026-12-24 ~22:22 CT): https://evar.cardiocrossreference.com shows "v1.9 · pass 11"; /data/recalls.json returns 200 and matches the repo; Recalls row renders in Table/Compact/Stacked at 390/1280 with no console errors or 404s.
- Rollback to v1.8: `git checkout v1.8 -- site && git commit -qm "Rollback to v1.8" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable` (v1.8 release commit 4c451cc).

## 2026-12-25 pass 12 — Jeff's answers to the 17 blank questions (feature branch `preview-pass12`)
- Jeff supplied answers for the 17 remaining current-US blanks (t32u). Each was checked independently against official sources before staging. Patch: `scripts/p15_pass12.py` (idempotent, over `verified/products.json`). Gap report: `verified/gap_report_pass12.md/.csv`.
- Staged (16 of 17 items):
  - Vela Proximal Endograft: indication, neck length >= 15 mm, neck angulation <= 60°, all stated as covered under the parent AFX2 Endovascular AAA System US indications (Endologix AFX2 QRG MM2612-ALL Rev 02 p. 2; VELA listed as an AFX2 system component p. 4). Catalog prefixes A22-/A25-/A28-/A31-/A34- with trailing " V" (GUDID brand "Vela Proximal Endograft System", 20 DIs; AFX2 QRG p. 22 and spec sheet list A25/A28/A34 only).
  - Ovation iX iliac limbs indication: covered under the Alto US IFU (FDA P120006/S031C, p. 4 components; pp. 13-14 section 2) + Endologix Oct 2025 Annual Clinical Update.
  - Endurant II/IIs limbs, Endurant II iliac extensions, Endurant II aortic extensions indications, and aortic extensions neck length/angulation: covered under the Endurant II/IIs US IFU M052195T001 Rev AC, p. 8 sections 1.1.3-1.1.5 and p. 10 section 2.
  - Fixation, official wording only (no source states "no hooks or barbs", so that claim was not added): CTAG (FDA SSED P040043/S051 p. 3 + Gore CTAG product page 6-33% oversizing/radial force); TBE (FDA P210032/S015D IFU p. 4; Aortic Component partially uncovered apices at the leading end only, Aortic Extender both ends); ZBIS (Cook IFU-IBU-V005 pp. 6-7).
  - INCRAFT: row kept; FDA PMA database P150002 shows Withdrawal Date 10/16/2025; status/markets updated; legacy prefixes AB, IL from FDA IFU P150002C pp. 59-60 labelled legacy/PMA withdrawn. GUDID still has no INCRAFT records (left blank).
  - NEXUS catalog prefixes A- (Arch), AC- (Ascending Curved), DE- (Descending Extension) from openFDA recall records Z-0685/0686/0687-2027 REF lists; NEXUS IFU P250033D pp. 9-10 examples are inconsistent (M-B.../D-...); GUDID version/model M-A-ES-1020/1021/1022.
- Held back: Vela materials (no official source names Vela with cobalt-chromium, DuraPly or the Pt/W marker).
- Gap counts: current US commercially sold 15 -> 1 blank of 375 (96.0% -> 99.7%); all US-approved 19 -> 4 of 441 (95.7% -> 99.1%); overall 55 -> 40 of 514 (89.3% -> 92.2%); non-US unchanged 36 of 73.

## 2026-12-25 v1.10 release (pass 12)
- Jeff approved in this bot's chat: "Push" (pt33u).
- `master` fast-forwarded to preview-pass12 (22fa27e), then `./release.sh v1.10` promoted preview pass 12 to root (site + view gates passed on root). Release commit 3eae7e3, tags v1.10 + stable; main = master. gh-pages untouched (1974e07).
- Fill rates: current US commercially sold 99.7% (1 of 375 blank: Vela materials); all US-approved 99.1% (4 of 441 blank); overall 92.2% (40 of 514 blank).
- INCRAFT: FDA PMA P150002 withdrawn Oct 16, 2025 (row kept, labelled).
- Rollback to v1.9: `git checkout v1.9 -- site && git commit -qm "Rollback to v1.9" && git tag -f stable && git push -q origin HEAD:main HEAD:master && git push -q -f origin stable` (v1.9 release commit 10aa753).
