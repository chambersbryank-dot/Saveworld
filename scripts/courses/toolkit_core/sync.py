#!/usr/bin/env python3
"""Bring the four general toolkit panels of every published course page to the shared source (TOOLKIT-001).

    NODE_PATH=<folder with katex 0.18.2> python3 scripts/courses/toolkit_core/sync.py [Page ...]

Reads the pages to find the panels, changes only text inside them, and rewrites the course's shared formula file when a formula changed.
Run it after a change in one of the three source modules or in extras.json, and after any rebuild of a page that has one of the panels.
Then run scripts/build-critical.py for the pages it names, and gate.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import toolkit_core as K  # noqa: E402
import os  # noqa: E402

os.chdir(K.ROOT)
import kx_external  # noqa: E402

want, src, changed = sys.argv[1:], K.canon(), []
for page, langs in K.pages().items():
    if want and page not in want:
        continue
    every = [g for g in K.LANGS if K.path(page, g).exists()]
    old = {g: K.path(page, g).read_text(encoding='utf-8') for g in every}
    full = {g: K.inline(old[g]) for g in every}
    new = {g: K.sync(full[g], page, g, src) if g in langs else full[g] for g in every}
    if new == full:
        continue
    if any('name="crs-kx"' in s for s in old.values()):
        new = kx_external.externalize(new, page + '.html')
    for g in every:
        if new[g] != old[g]:
            K.path(page, g).write_text(new[g], encoding='utf-8'); changed.append(str(K.path(page, g).relative_to(K.ROOT)))
print(len(changed), 'pages changed'); print(' '.join(changed))
