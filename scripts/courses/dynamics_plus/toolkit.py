"""Dynamics toolkit: the Physics I Toolkit panels (units, trig and components, vectors, equations, derivatives, integrals,
free-body diagrams, circular motion, scaling). All of them are used every week in Dynamics; the course book is the same
(OpenStax University Physics Volume 1), so their readings stay as they are."""
import copy
from phys1_plus.toolkit import PANELS as _P1

KEEP = ['tk-units', 'tk-trig', 'tk-vec', 'tk-quad', 'tk-derivs', 'tk-antideriv', 'tk-fbd', 'tk-circ', 'tk-prop']
PANELS = [copy.deepcopy(p) for p in _P1 if p['id'] in KEEP]
PANELS.sort(key=lambda p: KEEP.index(p['id']))
