"""Physics II toolkit: the Physics I Toolkit panels that Physics II uses every week (vectors, units, calculus).
Their readings point to OpenStax University Physics Volume 1 (book 'v1') instead of the course book."""
import copy
from phys1_plus.toolkit import PANELS as _P1

KEEP = ['tk-units', 'tk-trig', 'tk-vec', 'tk-derivs', 'tk-antideriv', 'tk-prop']
PANELS = []
for _p in _P1:
    if _p['id'] in KEEP:
        p = copy.deepcopy(_p)
        if isinstance(p['read'], str):
            p['read'] = ('v1', p['read'])
        PANELS.append(p)
PANELS.sort(key=lambda p: KEEP.index(p['id']))
