"""Per-course settings for scripts/course_ux.py (the Calculus I master design, Dec 14 2026).

Everything else (unit word, week ranges, sections, formula links, review date, sources) is read from each page.
  page            the English page (the other five languages are <lang>/<page>)
  base            the commit the six pages are read from: the page as Template+ left it, before this design step,
                  so a rerun gives the same result. Move it only after checking nothing else changed on the page.
  book            (name, OpenStax details URL) for the glance card, or None when the course has no single textbook
  review          ISO date the owner set for the footer review line (CAO), if it differs from the page at base
  extra_sources   url -> (author, year, title, description) for off-site links that have no Sources entry yet
"""
UX = {
    'calc1': {'no_guide_pdfs': True, 'print_unit': True, 'page': 'Calculus_I.html', 'base': 'f97eafb6d8a2e8ecdc6baca79001bc2511017ab4', 'review': '2026-12-14',
              'book': ('OpenStax Calculus Volume 1', 'https://openstax.org/details/books/calculus-volume-1')},
}
UX.update({
    'calc2': {'no_guide_pdfs': True, 'print_unit': True, 'page': 'Calculus_II.html', 'base': '286e3532e422c2c25eb87eb7a847fe9aa2478e7f',
              'book': ('OpenStax Calculus Volume 2', 'https://openstax.org/details/books/calculus-volume-2')},
    'chem1': {'review': '2026-12-14', 'page': 'General_Chemistry_I.html', 'base': '286e3532e422c2c25eb87eb7a847fe9aa2478e7f',
              'book': ('OpenStax Chemistry 2e', 'https://openstax.org/details/books/chemistry-2e')},
    # phys1, Dec 17 2026: Calc standard (no guide PDFs, Print this unit), applied to the live pages, not rebuilt from base
    'phys1': {'no_guide_pdfs': True, 'print_unit': True, 'review': '2026-12-14', 'page': 'Physics_I.html', 'base': '286e3532e422c2c25eb87eb7a847fe9aa2478e7f',
              'book': ('OpenStax University Physics Volume 1', 'https://openstax.org/details/books/university-physics-volume-1')},
    'cad': {'review': '2026-12-14', 'page': 'Engineering_Graphics_CAD.html', 'base': '286e3532e422c2c25eb87eb7a847fe9aa2478e7f', 'book': None},
})
UX['prog101'] = {'no_guide_pdfs': True, 'print_unit': True, 'page': 'Intro_to_Programming.html', 'base': 'ca5885ce84830369b333672195777242db4e48d2', 'review': '2026-12-14', 'book': None,
                 'pre': 'prog101_ux'}  # base: the page as Stage A (#715) left it, on main after #717
UX['calc3'] = {'no_guide_pdfs': True, 'print_unit': True, 'year': 2, 'review': '2026-12-14', 'page': 'Calculus_III.html', 'base': '347c5949d46444d3d39e90d2e3e74b4417d555ac',
               'book': ('OpenStax Calculus Volume 3', 'https://openstax.org/details/books/calculus-volume-3')}  # base: main after #727
UX['aero101'] = {'review': '2026-12-15', 'page': 'Intro_to_Aerospace_Engineering.html', 'base': 'b1d434ff7941ea6bd360303f6ede72bc3428db79', 'book': None, 'pre': 'aero101_ux'}  # base: main after #730; design only, aero101-tplus.py is not rerun

# Sophomore Year, Phase 1 design pass (owner go Dec 16 2026; Calculus I master). No guide PDFs; Print this unit.
# base = the stage A commit (course shell, scripts/apply-course-shell.py)
Y2 = dict(no_guide_pdfs=True, print_unit=True, review='2026-12-16', year=2)
UX['phys2'] = dict(Y2, base='709fdcefd46914dbe2beabc875ebd0dafceec02e', page='Physics_II.html', book=('OpenStax University Physics Volume 2', 'https://openstax.org/details/books/university-physics-volume-2'))
UX['dynamics'] = dict(Y2, base='709fdcefd46914dbe2beabc875ebd0dafceec02e', page='Dynamics.html', book=('OpenStax University Physics Volume 1', 'https://openstax.org/details/books/university-physics-volume-1'))
UX['circuits'] = dict(Y2, base='709fdcefd46914dbe2beabc875ebd0dafceec02e', page='Circuits.html', book=('OpenStax University Physics Volume 2', 'https://openstax.org/details/books/university-physics-volume-2'))
UX['statics'] = dict(Y2, base='4e470856', page='Statics.html', book=('Engineering Statics: Open and Interactive', 'https://engineeringstatics.org/'))
UX['mom'] = dict(Y2, base='4e470856', page='Mechanics_of_Materials.html', book=('OpenStax University Physics Volume 1', 'https://openstax.org/details/books/university-physics-volume-1'))
UX['diffeq'] = dict(Y2, base='4e470856', page='Differential_Equations.html', book=('Notes on Diffy Qs', 'https://www.jirka.org/diffyqs/'))
UX['linalg'] = dict(Y2, base='b719b5dc2dd0b57dc2a7b1a8e96b810250001989', page='Linear_Algebra.html', book=('Interactive Linear Algebra', 'https://textbooks.math.gatech.edu/ila/'))
UX['thermo'] = dict(no_guide_pdfs=True, print_unit=True, review='2026-12-16', year=3, page='Thermodynamics.html',
                    book=('OpenStax University Physics Volume 2', 'https://openstax.org/details/books/university-physics-volume-2'))

# Junior Year, Phase 1 design pass, batch 1 (owner go Dec 20 2026 10:13 HST; Calculus I master). No guide PDFs; Print this unit.
# base = the stage A commit (course shell, scripts/apply-course-shell.py)
Y3 = dict(no_guide_pdfs=True, print_unit=True, review='2026-12-20', year=3)
_UP1 = ('OpenStax University Physics Volume 1', 'https://openstax.org/details/books/university-physics-volume-1')
UX['aero1'] = dict(Y3, base='241fe4d807aba90ad260c7baef63053ee40f595b', page='Aerodynamics_I.html', book=_UP1)
UX['fluids'] = dict(Y3, base='241fe4d807aba90ad260c7baef63053ee40f595b', page='Fluid_Mechanics.html', book=_UP1)
UX['orbit'] = dict(Y3, base='241fe4d807aba90ad260c7baef63053ee40f595b', page='Orbital_Mechanics.html', book=_UP1)
# batch 2 (owner go Dec 20 2026 10:13 HST)
UX['perf'] = dict(Y3, base='f1e5a0860983cb371d0dd138ad0999d015963aea', page='Aircraft_Performance.html', book=('FAA Pilot’s Handbook of Aeronautical Knowledge', 'https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak'))
UX['struct'] = dict(Y3, base='f1e5a0860983cb371d0dd138ad0999d015963aea', page='Aerospace_Structures.html', book=_UP1)
UX['numerics'] = dict(Y3, base='f1e5a0860983cb371d0dd138ad0999d015963aea', page='Numerical_Methods.html', book=('OpenStax Calculus Volume 2', 'https://openstax.org/details/books/calculus-volume-2'))
# batch 3 (owner go Dec 20 2026 10:13 HST)
UX['probstat'] = dict(Y3, base='56db6a2b404ce33e9d324a8dc3a5bab53595c3e4', page='Probability_Statistics.html', book=('OpenStax Introductory Statistics 2e', 'https://openstax.org/details/books/introductory-statistics-2e'))

# Senior Year, Phase 1 design pass, batch 1 (approved by Bryan Dec 27 2026 10:19 PM HST, board #871 item 5; Calculus I master). No guide PDFs; Print this unit.
# base = the stage A commit (course shell, scripts/apply-course-shell.py)
Y4 = dict(no_guide_pdfs=True, print_unit=True, year=4)   # no 'review': the page keeps its own CAO review date, since a design pass reviews no content
_Y4B1 = '46bee02d1059ecd633deea3a3e08f784eb6f421e'
_SEHB = ('NASA Systems Engineering Handbook', 'https://www.nasa.gov/reference/systems-engineering-handbook/')
UX['scdesign'] = dict(Y4, review='2026-12-29', base=_Y4B1, page='Spacecraft_Design.html', book=('NASA State-of-the-Art Small Spacecraft Technology', 'https://www.nasa.gov/smallsat-institute/sst-soa/'))
UX['heat'] = dict(Y4, review='2026-12-29', base=_Y4B1, page='Heat_Transfer.html', book=('A Heat Transfer Textbook, 6th edition', 'https://ahtt.mit.edu/'))
UX['avionics'] = dict(Y4, review='2026-12-29', base=_Y4B1, page='Avionics_Systems_Engineering.html', book=_SEHB)
UX['sustain'] = dict(Y4, review='2026-12-29', base='b53537ecac33f2376a6fb4e42d11bb52c55bc5bb', page='Sustainable_Aviation.html', book=None)   # no single textbook: its free sources are listed under Course readings
UX['capstone'] = dict(Y4, review='2026-12-29', base=_Y4B1, page='Capstone_Design.html', book=_SEHB)
# batch 2: Flight Dynamics & Controls (base = its stage A commit) and Propulsion (already in the shell; base = main after #923). No single textbook.
UX['fdc'] = dict(Y4, review='2026-12-29', pre='fdc_ux', base='96dbcd6dabf4151a9c57b56a266019a948889217', page='Flight_Dynamics_Controls.html', book=None, extra_sources={
    'https://ocw.mit.edu/courses/16-333-aircraft-stability-and-control-fall-2004/': ('MIT OpenCourseWare', '2004', '16.333 Aircraft stability and control (Fall 2004)', '[Course materials]', 'ocw'),
    'https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/': ('MIT OpenCourseWare', '2010', '16.30 Feedback control systems (Fall 2010)', '[Course materials]', 'ocw')})
UX['prop'] = dict(Y4, review='2026-12-29', base='2160a53386862cbeedea4316f0999cbf958bd3e6', page='Propulsion.html', book=None, pre='prop_ux')
