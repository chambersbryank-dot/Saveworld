# Resume notes (Dec 6, 2026 ~9:00 PM HST)
- Batch A shipped: PR #557 (pages) + #561 (hreflang, fr/es/it Instituto Terra titles, build-critical). Both merged, live, IndexNow 200.
- Next: batch B (California Condor, BOS Foundation, Seine/SIAAP): add list B to scripts/batch-1206-pages.py, rows to batch-1206-tr.py, run `python3 scripts/batch-1206.py b` ONCE, build-map.py --no-fetch, he_map_patch.py b + build-map-he.py, build-search.mjs, build-critical.py, then PR.
- Builder now adds full hreflang automatically. Watch title-duplicate for proper-noun titles in fr/es/it.
# Update Dec 6, 2026 ~10:45 PM HST
- Batch B shipped: PR #564 (merge 31b9b9ba), live, IndexNow 200. Count 312, horizon 0.
- Builder now uses Instituto_Terra.html as shell (Cabo_Pulmo.html carries a full teacher sheet now). Translations for B in scripts/batch-1206-tr-b.py; batch C goes in scripts/batch-1206-tr-c.py (auto-loaded) and list C in scripts/batch-1206-pages.py.
- Batch C run order: python3 scripts/batch-1206.py c (once; reads old_total 312) -> build-map.py --no-fetch -> python3 /workspace/saveworld-solutions-work/he_map_patch.py c -> build-map-he.py -> node scripts/build-search.mjs (~6 min, background) -> seo-lint check.
- NEVER run `git checkout -- .` (it wiped uncommitted script edits once). Commit scripts early.
- build-critical.py needs Playwright chromium_headless_shell-1243, now missing from ~/.cache/ms-playwright (try `playwright install chromium-headless-shell`). Main is STALE for critical CSS since #563 (footer-v2.css changed): ~1500 pages; not caused by my PRs.
- Batch C horizon page (Mouse-Free Marion): total counted separately -> hub_counts counts the card; check wire_counts so site total stays 312+2=314 (Colorado, Macquarie) and horizon=1.
