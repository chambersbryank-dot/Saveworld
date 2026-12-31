#!/usr/bin/env python3
"""Usage: python3 scripts/teacher-sheet-figs-argo.py [--lang en|it|es]. Argo Tes figures (Dec 18, 2026): blank depth-temperature axes for Student page A, and the answer graph.
Own artwork drawn with matplotlib; practice values only (made up for the lesson). DejaVu Sans (free license)."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'assets/teacher-sheets/img/Argo'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.edgecolor': '#0b3d5c', 'axes.labelcolor': '#0b3d5c',
                     'xtick.color': '#0b3d5c', 'ytick.color': '#0b3d5c'})
D = [0, 100, 200, 400, 800, 1000, 2000]; Tm = [28.0, 27.0, 22.0, 10.0, 6.0, 4.5, 2.2]
LABELS = {
    'en': ('Temperature (°C), practice values', 'Depth (meters)',
           'Fastest cooling:\n200 to 400 m,\n6.0 °C per 100 m'),
    'it': ('Temperatura (°C), valori di esercitazione', 'Profondità (metri)',
           'Raffreddamento più rapido:\nda 200 a 400 m,\n6,0 °C ogni 100 m'),
    'es': ('Temperatura (°C), valores de práctica', 'Profundidad (metros)',
           'Enfriamiento más rápido:\nde 200 a 400 m,\n6,0 °C por cada 100 m'),
}

def axes(ax, lang):
    temperature, depth, _ = LABELS[lang]
    ax.set_xlim(0, 32); ax.set_ylim(2000, 0)   # Dec 18: room on the right for the 27.0 °C label
    ax.xaxis.tick_top(); ax.xaxis.set_label_position('top')
    ax.set_xticks(range(0, 31, 5)); ax.set_xticks(range(0, 31, 1), minor=True)
    ax.set_yticks(range(0, 2001, 200)); ax.set_yticks(range(0, 2001, 100), minor=True)
    ax.set_yticklabels([f'{v:,}'.replace(',', '.' if lang != 'en' else ',') for v in range(0, 2001, 200)])
    ax.grid(which='major', color='#8a9aa6', lw=.8); ax.grid(which='minor', color='#d5dde3', lw=.5)
    ax.set_xlabel(temperature, fontweight='bold', labelpad=8)
    ax.set_ylabel(depth, fontweight='bold')

def render(lang):
    out = OUTPUT if lang == 'en' else OUTPUT / lang
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7.4, 4.5), dpi=200); axes(ax, lang)
    fig.tight_layout(); fig.savefig(out / 'fig-profile-blank.png', facecolor='white'); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6.6, 6.2), dpi=200); axes(ax, lang)
    ax.axhspan(200, 400, color='#f2cf63', alpha=.45, lw=0)
    ax.plot(Tm, D, color='#0b3d5c', lw=2.4, marker='o', ms=6, mfc='#2bb3a5', mec='#0b3d5c')
    POS = {0: (-10, -5, 'right', 'top'), 100: (6, -6, 'left', 'top'), 200: (-8, 6, 'right', 'bottom')}
    for t, d in zip(Tm, D):
        dx, dy, ha, va = POS.get(d, (9, -4, 'left', 'center'))
        value = f'{t:.1f}' if lang == 'en' else f'{t:.1f}'.replace('.', ',')
        ax.annotate(f'{value} °C', (t, d), textcoords='offset points', xytext=(dx, dy), ha=ha, va=va, fontsize=9.5, color='#0b3d5c')
    ax.text(31.4, 640, LABELS[lang][2], ha='right', va='center', fontsize=10, bbox=dict(boxstyle='round,pad=.4', fc='#fbefc4', ec='#d9b64a'), fontweight='bold', color='#0b3d5c')
    fig.tight_layout(); fig.savefig(out / 'fig-profile-answer.png', facecolor='white'); plt.close(fig)
    print('figs', out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lang', choices=LABELS, default='en')
    render(parser.parse_args().lang)
