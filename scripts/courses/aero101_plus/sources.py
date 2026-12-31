"""AERO 101 Sources list data (Dec 14 2026): read by scripts/aero101-tplus.py.

Every external link on the page gets a numbered APA 7 entry. Titles are the pages' own titles as the course already
names them in its links; dates are given only where the page or series states them, otherwise (n.d.).
OpenStax entries carry CC BY-NC-SA 4.0 and "Access for free at openstax.org." (added by the builder).
"""
CC = 'ccncsa'

BOOKS = {
    'up1': {'details': 'https://openstax.org/details/books/university-physics-volume-1',
            'pages': 'https://openstax.org/books/university-physics-volume-1/pages/',
            'title': 'University physics volume 1', 'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016',
            'secs': {'1.2': 'Units and Standards', '1.3': 'Unit Conversion', '1.4': 'Dimensional Analysis', '1.6': 'Significant Figures',
                     '1.7': 'Solving Problems in Physics', '2.2': 'Coordinate Systems and Components of a Vector',
                     '5': 'Newton’s Laws of Motion: Introduction'}},
    'a2e': {'details': 'https://openstax.org/details/books/algebra-and-trigonometry-2e',
            'pages': 'https://openstax.org/books/algebra-and-trigonometry-2e/pages/',
            'title': 'Algebra and trigonometry 2e', 'authors': 'Abramson, J., et al.', 'yr': '2021',
            'secs': {'1.2': 'Exponents and Scientific Notation', '1.3': 'Radicals and Rational Exponents', '4.1': 'Linear Functions',
                     '6.3': 'Logarithmic Functions', '7.1': 'Angles'}},
    'c1': {'details': 'https://openstax.org/details/books/calculus-volume-1',
           'pages': 'https://openstax.org/books/calculus-volume-1/pages/',
           'title': 'Calculus volume 1', 'authors': 'Strang, G., Herman, E., et al.', 'yr': '2016', 'secs': {}},
}

G = 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/'
GRC = 'NASA Glenn Research Center'
OCW = 'MIT OpenCourseWare'
# url: (author, year, title, description, license)
WEB = {
    'https://eaglepubs.erau.edu/introductiontoaerospaceflightvehicles/': ('Leishman, J. G.', 'n.d.', 'Introduction to aerospace flight vehicles', '[Open textbook]. Embry-Riddle Aeronautical University', ''),
    'https://ocw.mit.edu/courses/16-00-introduction-to-aerospace-engineering-and-design-spring-2003/pages/syllabus/': (OCW, '2003', '16.00 Introduction to aerospace engineering and design (Spring 2003): Syllabus', '[Course materials]', CC),
    'https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/pages/fluid-mechanics/': (OCW, '2005', '16.01–16.04 Unified engineering I, II, III & IV (Fall 2005–Spring 2006): Fluid mechanics', '[Course materials]', CC),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes': ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, chapter 4: Two classes of SI units and SI prefixes (Special Publication 811)', '', ''),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9': ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, appendix B.9: Factors for units listed by kind of quantity or field of science (Special Publication 811)', '', ''),
    G + 'earth-atmosphere-equation-metric/': (GRC, 'n.d.', 'Earth atmosphere model: Metric units', '. Beginner’s guide to aeronautics', ''),
    'https://images.nasa.gov/details/AFRC2024-0110-13': ('NASA/Steve Freeman', '2024', 'AFRC2024-0110-13', '[Photograph]. NASA Image and Video Library', ''),
    G + 'four-forces-on-an-airplane/': (GRC, 'n.d.', 'Four forces on an airplane', '. Beginner’s guide to aeronautics', ''),
    'https://airandspace.si.edu/collection-objects/1903-wright-flyer/nasm_A19610048000': ('Smithsonian National Air and Space Museum', 'n.d.', '1903 Wright Flyer', '', ''),
    'https://www.nasa.gov/aeronautics/sustainable-aviation/': ('NASA', 'n.d.', 'Sustainable aviation', '', ''),
    G: (GRC, 'n.d.', 'Beginner’s guide to aeronautics', '', ''),
    G + 'lift-equation/': (GRC, 'n.d.', 'The lift equation', '. Beginner’s guide to aeronautics', ''),
    'https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak': ('Federal Aviation Administration', 'n.d.', 'Pilot’s handbook of aeronautical knowledge', '', ''),
    'https://www.grc.nasa.gov/WWW/K-12/BGA/Melissa/lift_equation_ans.htm': (GRC, 'n.d.', 'Lift equation worksheet: Answers', '', ''),
    G + 'drag-equation/': (GRC, 'n.d.', 'The drag equation', '. Beginner’s guide to aeronautics', ''),
    G + 'bernoullis-equation/': (GRC, 'n.d.', 'Bernoulli’s equation', '. Beginner’s guide to aeronautics', ''),
    G + 'bernoulli-and-newton/': (GRC, 'n.d.', 'Bernoulli and Newton', '. Beginner’s guide to aeronautics', ''),
    G + 'induced-drag-coefficient/': (GRC, 'n.d.', 'Induced drag coefficient', '. Beginner’s guide to aeronautics', ''),
    'https://www.nasa.gov/stem-content/foilsim/': (GRC, 'n.d.', 'FoilSim', '[Interactive simulation]. NASA', ''),
    G + 'glide-angle/': (GRC, 'n.d.', 'Glide angle', '. Beginner’s guide to aeronautics', ''),
    G + 'thrust-to-weight-ratio/': (GRC, 'n.d.', 'Thrust to weight ratio', '. Beginner’s guide to aeronautics', ''),
    G + 'aircraft-rotations/': (GRC, 'n.d.', 'Aircraft rotations', '. Beginner’s guide to aeronautics', ''),
    'https://www.energy.gov/eere/bioenergy/sustainable-aviation-fuels': ('U.S. Department of Energy', 'n.d.', 'Sustainable aviation fuels', '', ''),
    G + 'specific-impulse/': (GRC, 'n.d.', 'Specific impulse', '. Beginner’s guide to aeronautics', ''),
    G + 'ideal-rocket-equation/': (GRC, 'n.d.', 'Ideal rocket equation', '. Beginner’s guide to aeronautics', ''),
    G + 'rocket-thrust-equation/': (GRC, 'n.d.', 'Rocket thrust equation', '. Beginner’s guide to aeronautics', ''),
    'https://science.nasa.gov/learn/basics-of-space-flight/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'Basics of space flight', '', ''),
    'https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html': ('NASA Space Science Data Coordinated Archive', 'n.d.', 'Earth fact sheet', '', ''),
    'https://www.epa.gov/regulations-emissions-vehicles-and-engines/regulations-greenhouse-gas-emissions-aircraft': ('U.S. Environmental Protection Agency', 'n.d.', 'Regulations for greenhouse gas emissions from aircraft', '', ''),
}

# films: YouTube id -> extra film for the Unit 1 featured player (the others come from courses/aero101_watch.VIDEOS)
FEATURED = {'L_mJxmO7_8A': {'id': 'L_mJxmO7_8A', 'kind': 'nasa', 'title': 'The Wright Brothers', 'length': '6:01',
                            'source': 'NASA Connect', 'page': 'https://www.youtube.com/watch?v=L_mJxmO7_8A'}}
