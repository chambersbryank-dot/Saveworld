"""MATH 220 Template+ content: English draft first; use TPLUS_LANGS=en."""
from pathlib import Path
import json
import os
from calc2_plus.course import CFG as C2
from .common import T
from ux_courses import UX

BOOK = "https://www.jirka.org/diffyqs/html/"
DIRECT = "https://www.jirka.org/diffyqs/"
OCW = "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/"
CATALOG = {
    "1.2": ("Slope fields", "slopefields_section.html"),
    "1.3": ("Separable equations", "separable_section.html"),
    "1.4": ("Linear equations and the integrating factor", "intfactor_section.html"),
    "1.6": ("Autonomous equations", "auteq_section.html"),
    "1.7": ("Numerical methods: Euler’s method", "numer_section.html"),
    "1.8": ("Exact equations", "exact_section.html"),
    "2.1": ("Second-order linear ODEs", "solinear_section.html"),
    "2.2": ("Constant coefficient equations", "sec_ccsol.html"),
    "2.4": ("Mechanical vibrations", "sec_mv.html"),
    "2.5": ("Nonhomogeneous equations", "sec_nonhom.html"),
    "2.6": ("Forced oscillations and resonance", "forcedo_section.html"),
    "3.1": ("Introduction to systems of ODEs", "sec_introtosys.html"),
    "3.4": ("Eigenvalue method", "eigenmethod_section.html"),
    "3.5": ("Two-dimensional systems and their vector fields", "sec_twodimaut.html"),
    "4.2": ("Trigonometric series", "ts_section.html"),
    "4.3": ("More on Fourier series", "moreonfourier_section.html"),
    "4.6": ("PDEs, separation of variables, and the heat equation", "heateq_section.html"),
    "6.1": ("The Laplace transform", "laplace_section.html"),
    "6.2": ("Transforms of derivatives and ODEs", "transformsofders_section.html"),
    "6.3": ("Convolution", "convolution_section.html"),
    "6.4": ("Dirac delta and impulse response", "diracdelta_section.html"),
    "7.1": ("Power series", "powerseries_section.html"),
    "7.2": ("Series solutions of linear second-order ODEs", "seriessols_section.html"),
    "8.1": ("Linearization, critical points, and equilibria", "linearization_section.html"),
    "8.2": ("Stability and classification", "nlinstability_section.html"),
    "8.3": ("Applications of nonlinear systems", "nlinapps_section.html"),
}
# Official MIT resource page is a usable alternative when the separate YouTube publication date or
# full runtime has not yet been verified. Never substitute an OCW excerpt length for its parent film.
FILM_UNITS = {
    "linear": ("Solutions to Linear First Order ODE’s", "solutions-to-linear-first-order-odes", "tVzaX9u6YAE"),
    "autonomous": ("First Order Autonomous Equations", "first-order-autonomous-equations", "te6Mplq3DCU"),
    "second": ("Constant Coefficient Second Order Homogeneous DE’s", "constant-coefficient-second-order-homogeneous-des", "vP-oRQqmeg4"),
    "resonance": ("Resonance in the Undamped System", "resonance-in-the-undamped-system", "Y9_zrupnz0Q"),
    "laplace": ("Laplace Transform", "laplace-transform", "sZ2qulI6GEk"),
    "eigen": ("Complex Eigenvalues: Example", "complex-eigenvalues-example", "hEtWqTPPXuc"),
    "nonlinear": ("The Relation Between Nonlinear Systems and First-order ODE’s", "the-relation-between-nonlinear-systems-and-first-order-odes", "kRR9EVzr4lc"),
    "euler": ("Euler's Method", "eulers-method", "LbKKzMag5Rc"),
    "fourier": ("Convergence of Fourier Series", "convergence-of-fourier-series", "xWa5_OXI6VM"),
}
FILM_URLS = {k: OCW + "resources/" + slug + "/" for k, (_, slug, _) in FILM_UNITS.items()}
HERE = Path(__file__).resolve().parent
video_db = json.loads((HERE.parent / "film_meta.json").read_text(encoding="utf8"))
manifest = json.loads((HERE.parents[2] / "assets/data/media-manifest.json").read_text(encoding="utf8"))
VP = "MIT 18.03 Differential Equations (Spring 2006), MIT OpenCourseWare"
FILMS = {vid: ("MIT 18.03 Lec 2: Euler’s Numerical Method" if vid == "LbKKzMag5Rc" else rec["title"], VP, rec["seconds"], rec["upload_date"])
         for _, (_, _, vid) in FILM_UNITS.items()
         if vid and (rec := video_db.get(vid)) and rec.get("seconds") and rec.get("upload_date")}
WEB = {
    DIRECT: ("Lebl, J.", "2026", "Notes on Diffy Qs: Differential equations for engineers",
             "[Version 6.12; CC BY-SA 4.0]", ""),
    OCW: ("Massachusetts Institute of Technology OpenCourseWare", "2011",
          "18.03SC Differential equations (Fall 2011)", "[Course materials]", "ccncsa"),
    "https://www.epa.gov/greatlakes/physical-features-great-lakes":
        ("U.S. Environmental Protection Agency", "n.d.", "Physical features of the Great Lakes", "", ""),
    "https://www.epa.gov/ghgemissions/understanding-global-warming-potentials":
        ("U.S. Environmental Protection Agency", "n.d.", "Understanding global warming potentials", "", ""),
    "https://www.fisheries.noaa.gov/topic/population-assessments":
        ("NOAA Fisheries", "n.d.", "Population assessments", "", ""),
    "https://www.energy.gov/eere/wind/how-do-wind-turbines-work":
        ("U.S. Department of Energy", "n.d.", "How do wind turbines work?", "", ""),
    "https://phet.colorado.edu/en/simulations/masses-and-springs":
        ("PhET Interactive Simulations, University of Colorado Boulder", "n.d.", "Masses and springs", "[Interactive simulation]", ""),
    "https://earthobservatory.nasa.gov/features/CarbonCycle":
        ("Riebeek, H.", "2011, June 16", "The carbon cycle", ". NASA Earth Observatory", ""),
    "https://gml.noaa.gov/ccgg/trends/":
        ("NOAA Global Monitoring Laboratory", "n.d.", "Trends in atmospheric carbon dioxide", "[Data and graphs]", ""),
    "https://www.nps.gov/isro/learn/nature/wolves.htm":
        ("U.S. National Park Service", "n.d.", "Wolves", ". Isle Royale National Park", ""),
    "https://www.isleroyalewolf.org/":
        ("Wolves and Moose of Isle Royale", "n.d.", "The wolves and moose of Isle Royale", "", ""),
    "https://earthobservatory.nasa.gov/features/EnergyBalance":
        ("Lindsey, R.", "2009, January 14", "Climate and Earth’s energy budget", ". NASA Earth Observatory", ""),
    "https://www.ipcc.ch/report/ar6/wg1/":
        ("Intergovernmental Panel on Climate Change", "2021", "Climate change 2021: The physical science basis", "", ""),
    "https://digitalcommons.trinity.edu/mono/8/":
        ("Trench, W. F.", "2013", "Elementary differential equations with boundary value problems", ". Trinity University Digital Commons", ""),
    "https://creativecommons.org/licenses/by-sa/4.0/":
        ("Creative Commons", "n.d.", "Attribution-ShareAlike 4.0 International", "[License deed]", ""),
}
WEB.update({BOOK + slug: ("Lebl, J.", "2026", title, "In Notes on Diffy Qs (Version 6.12; CC BY-SA 4.0)", "")
            for title, slug in CATALOG.values()})
WEB.update({FILM_URLS[alias]: ("Massachusetts Institute of Technology OpenCourseWare", "2011",
            title, "[Video]. 18.03SC Differential Equations", "ccncsa")
            for alias, (title, _, _) in FILM_UNITS.items()})

TWO = dict(C2["book"])
TWO["secs"] = dict(TWO["secs"], **{"4.4": "The Logistic Equation"})
TWO["slug"] = dict(TWO.get("slug", {}), **{"4.4": "4-4-the-logistic-equation"})
CFG = {
    "page": "Differential_Equations.html",
    "base": os.environ.get("TPLUS_BASE", "4e470856c209ec93d5ea90a74fa27f96420146aa"),
    "units": 9, "book": {"kind": "notes", "name": "Notes on Diffy Qs", "short": "Lebl",
                         "secs": {k: (title, BOOK + slug) for k, (title, slug) in CATALOG.items()}},
    "other_books": {"c2": TWO}, "films": FILMS,
    "film_who": lambda source: ("MIT OpenCourseWare", "YouTube"),
    "posters": {vid: manifest[f"courses/posters/{vid}.webp"]["url"]
                for vid in FILMS if f"courses/posters/{vid}.webp" in manifest},
    "web": WEB, "and": C2["and"],
    "refresh": T("Need a refresher? Review {links} in the Differential Equations Toolkit."),
    "toolkit": {"id": "diffeq-toolkit", "title": T("Differential Equations Toolkit"),
                "intro": T("Refresh the algebra, calculus, and matrix tools used in this course. Each panel has a worked example and practice with answers.")},
    "how": {
        "lead": T("A differential equation tells you how a quantity changes. First choose the method that fits the equation, then use the starting or boundary values to select the response."),
        "steps": [T("Name the unknown, independent variable, units, and interval."),
                  T("Identify the order and decide whether the model is linear, separable, autonomous, or a coupled system."),
                  T("Find a derivative, integral, transform, numerical step, or mode that matches the class of problem."),
                  T("Apply the initial or boundary conditions after constructing the appropriate solution family."),
                  T("Verify the result by substitution when possible. Check signs, units, assumptions, and limiting cases.")],
        "after": T("Progress from symbolic work to a plot or a short numerical calculation when it helps. Compare models or estimates only on intervals where their assumptions apply."),
    },
    "guide": None, "hook": "diffeq_plus.watch_links", "ux": UX["diffeq"], "spread_ok": "balance", "subs": True,
    "base_fix": [
        ("10 units in order:", "9 units in order:"),
        ("Euler steps along the slope: y_{n+1} = y_n + h f(t_n, y_n).",
         "Euler steps along the slope: y<sub>n+1</sub> = y<sub>n</sub> + h f(t<sub>n</sub>, y<sub>n</sub>)."),
        # Dec 29 2026: two title formulas of the old page were cut at a comma or had lost their brackets (all six languages)
        ('aria-label="y\' = f(x', 'aria-label="y′ = f(x, y)'), ('data-eq="y&#x27; = f(x"', 'data-eq="y′ = f(x, y)"'), ("L{eᵃᵗ} = 1/s-a", "L{eᵃᵗ} = 1/(s − a)"),
    ],
}
# Dec 19 2026: the Arabic and Hebrew base pages still had y_{n+1} in the Euler key concept (the English one is fixed in base_fix)
CFG["fix_text"] = [("y_{n+1} = y_n +", "y<sub>n+1</sub> = y_n +")]
CFG["css_v"] = {"courses.css": "20261224a", "mobile-fix.css": "20261219c"}  # diffeq is in the Calc I course-id lists; same versions as Calc I
