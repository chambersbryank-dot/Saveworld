"""Circuits toolkit (Dec 16 2026): seven panels already worked by hand in Physics I, Calculus II, Calculus III and
Flight Dynamics, all used every week in Circuits: units and prefixes, trigonometry, Cramer's rule (nodal and mesh
systems), complex numbers (phasors), exponentials (RC, RL and RLC transients), derivatives (i = C dv/dt, v = L di/dt)
and quadratics (the RLC characteristic equation). Their readings are in the other_books of course.py."""
import copy
from phys1_plus.toolkit import PANELS as _P1
from calc2_plus.toolkit import PANELS as _C2
from calc3_plus.toolkit import PANELS as _C3
from fdc_plus.toolkit import PANELS as _FDC


def _get(panels, pid, **over):
    return {**copy.deepcopy([p for p in panels if p['id'] == pid][0]), **over}


PANELS = [
    _get(_P1, 'tk-units', read=('up1', '1.3')),
    _get(_P1, 'tk-trig'),
    _get(_C3, 'tk-det'),
    _get(_FDC, 'tk-complex'),
    _get(_C2, 'tk-explog'),
    _get(_P1, 'tk-derivs'),
    _get(_P1, 'tk-quad'),
]
