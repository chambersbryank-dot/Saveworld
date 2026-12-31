"""Mechanics of Materials toolkit (Dec 17 2026): six panels already worked by hand in Physics I and Calculus III, all used
every week in Mechanics of Materials: units and prefixes (MPa, GPa, mm), trigonometry (stress on an inclined plane),
free-body diagrams (internal forces), Cramer's rule (statically indeterminate members), proportional reasoning (how
stress, twist and deflection scale with size) and antiderivatives (the elastic curve). Their readings are in the other_books of course.py."""
import copy
from phys1_plus.toolkit import PANELS as _P1
from calc3_plus.toolkit import PANELS as _C3


def _get(panels, pid, **over):
    return {**copy.deepcopy([p for p in panels if p['id'] == pid][0]), **over}


PANELS = [
    _get(_P1, 'tk-units', read=('up1', '1.3')),
    _get(_P1, 'tk-trig'),
    _get(_P1, 'tk-fbd', read=('up1', '5.7')),
    _get(_C3, 'tk-det'),
    _get(_P1, 'tk-prop', read=('up1', '1.4')),
    _get(_P1, 'tk-antideriv'),
]
