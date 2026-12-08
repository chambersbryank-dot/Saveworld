# -*- coding: utf-8 -*-
"""Translate leftover AERO 410 Units 11-13 body text. Not part of the site."""
from pathlib import Path
import json, re, sys

# English -> {fr,es,it,ar,he}
# Official titles in quotes, formulas, unit symbols, and published resource names stay in English.

T = {}

def add(en, fr, es, it, ar, he):
    if en in T and T[en] != {"fr": fr, "es": es, "it": it, "ar": ar, "he": he}:
        raise SystemExit("duplicate/conflict: " + en[:80])
    T[en] = {"fr": fr, "es": es, "it": it, "ar": ar, "he": he}

# placeholder filled below
print("module header ok")
