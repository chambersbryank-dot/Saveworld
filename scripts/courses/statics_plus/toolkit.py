"""Statics toolkit (Dec 16 2026): seven panels already worked by hand in Physics I, Calculus I and Calculus III, all used every
week in Statics: units, trigonometry and components, vectors, free-body diagrams, Cramer's rule (two and three equilibrium
equations), proportional reasoning and antiderivatives (centroids by integration). Their readings are in the other_books of course.py."""
import copy
from phys1_plus.toolkit import PANELS as _P1
from calc3_plus.toolkit import PANELS as _C3


def _get(panels, pid, **over):
    return {**copy.deepcopy([p for p in panels if p['id'] == pid][0]), **over}


PANELS = [
    _get(_P1, 'tk-units', read=('up1', '1.3')),
    _get(_P1, 'tk-trig'),
    _get(_P1, 'tk-vec', read=('up1', '2.3')),
    _get(_P1, 'tk-fbd', read=('up1', '5.7')),
    _get(_C3, 'tk-det'),
    _get(_P1, 'tk-prop', read=('up1', '1.4')),
    _get(_P1, 'tk-antideriv'),
]
