"""Flight Dynamics & Controls (AERO 420): one step before the Calculus I design (scripts/course_ux.py), Senior design pass, Dec 28 2026.
The 20 film posters are not in the repo, so every thumbnail on the page was blank. They now come from the media server, as on the
newer courses (added by the film-posters workflow, run 52368807906). Nothing else on the page is changed."""
import json
import os
import re


def pre(s, lang, root):
    m = json.load(open(os.path.join(root, 'assets/data/media-manifest.json'), encoding='utf-8'))
    text = json.dumps(m)

    def one(x):
        assert f'courses/posters/{x[1]}.webp' in text, x[1]
        return f'src="https://media.savingplanets.com/courses/posters/{x[1]}.webp"'
    s, n = re.subn(r'src="(?:\.\./)?assets/courses/posters/([\w-]{11})\.webp"', one, s)
    assert n >= 20, n
    return s
