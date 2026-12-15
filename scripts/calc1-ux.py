#!/usr/bin/env python3
"""Calculus I design (Dec 14 2026): now built by the shared scripts/course_ux.py (course id calc1, settings in
scripts/courses/ux_courses.py). Kept so the old command still works:  python3 scripts/calc1-ux.py [--check]"""
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.call([sys.executable, os.path.join(here, 'course_ux.py'), 'calc1'] + sys.argv[1:]))
