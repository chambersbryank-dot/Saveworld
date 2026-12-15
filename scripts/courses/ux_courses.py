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
    'calc1': {'page': 'Calculus_I.html', 'base': 'f97eafb6d8a2e8ecdc6baca79001bc2511017ab4', 'review': '2026-12-14',
              'book': ('OpenStax Calculus Volume 1', 'https://openstax.org/details/books/calculus-volume-1')},
}
