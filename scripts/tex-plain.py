"""Plain-text version of a TeX equation, for the .crs-eqtext fallback line under each rendered equation.

    from tex_plain import tex_plain      (import with importlib: the file name has a dash)

Greek letters and operators become Unicode, fractions become (a)/(b), roots become √(x), and
sub/superscripts become Unicode where a glyph exists, otherwise _(x) / ^(x).
"""
import re

GREEK = {'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'delta': 'δ', 'epsilon': 'ε', 'varepsilon': 'ε', 'zeta': 'ζ', 'eta': 'η',
         'theta': 'θ', 'vartheta': 'ϑ', 'iota': 'ι', 'kappa': 'κ', 'lambda': 'λ', 'mu': 'μ', 'nu': 'ν', 'xi': 'ξ', 'pi': 'π',
         'rho': 'ρ', 'sigma': 'σ', 'tau': 'τ', 'upsilon': 'υ', 'phi': 'φ', 'varphi': 'φ', 'chi': 'χ', 'psi': 'ψ', 'omega': 'ω',
         'Gamma': 'Γ', 'Delta': 'Δ', 'Theta': 'Θ', 'Lambda': 'Λ', 'Xi': 'Ξ', 'Pi': 'Π', 'Sigma': 'Σ', 'Phi': 'Φ', 'Psi': 'Ψ', 'Omega': 'Ω'}
SYMS = {'cdot': '·', 'times': '×', 'to': '→', 'rightarrow': '→', 'Rightarrow': '⇒', 'Leftrightarrow': '⇔', 'leftrightarrow': '↔',
        'leftarrow': '←', 'le': '≤', 'leq': '≤', 'ge': '≥', 'geq': '≥', 'neq': '≠', 'ne': '≠', 'approx': '≈', 'sim': '∼',
        'propto': '∝', 'infty': '∞', 'sum': '∑', 'prod': '∏', 'int': '∫', 'oint': '∮', 'pm': '±', 'mp': '∓', 'partial': '∂',
        'nabla': '∇', 'forall': '∀', 'exists': '∃', 'in': '∈', 'notin': '∉', 'subset': '⊂', 'circ': '°', 'degree': '°',
        'ldots': '…', 'cdots': '…', 'dots': '…', 'equiv': '≡', 'cdotp': '·', 'll': '≪', 'gg': '≫', 'perp': '⊥', 'angle': '∠',
        'hbar': 'ħ', 'ell': 'ℓ', 'sqrt': '√', 'prime': '′', 'mid': '|', 'vert': '|', 'Vert': '‖', 'cup': '∪', 'cap': '∩',
        'bullet': '•', 'star': '*', 'div': '÷', 'langle': '⟨', 'rangle': '⟩', 'lfloor': '⌊', 'rfloor': '⌋', 'lceil': '⌈', 'rceil': '⌉'}
FUNCS = {'sin', 'cos', 'tan', 'cot', 'sec', 'csc', 'ln', 'log', 'exp', 'max', 'min', 'lim', 'det', 'arcsin', 'arccos', 'arctan', 'sinh', 'cosh', 'tanh', 'sup', 'inf', 'gcd', 'deg', 'dim', 'ker'}
SUP = dict(zip('0123456789+-=()abcdefghijklmnoprstuvwxyz', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻ'))
SUP['*'] = '*'
SUP['°'] = '°'
SUP['′'] = '′'
SUB = dict(zip('0123456789+-=()aehijklmnoprstuvx', '₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ'))
SPACES = {',', ';', ':', '!', ' ', '>', '<'}
ACCENT = {'bar': '\u0304', 'vec': '\u20d7', 'hat': '\u0302', 'dot': '\u0307', 'ddot': '\u0308', 'tilde': '\u0303'}


def _group(s, i):
    """s[i] is '{': return (content, index after the matching '}')."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == '{':
            depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def _arg(s, i):
    while i < len(s) and s[i] == ' ':
        i += 1
    if i >= len(s):
        return '', i
    if s[i] == '{':
        return _group(s, i)
    if s[i] == '\\':
        m = re.match(r'\\[A-Za-z]+|\\.', s[i:])
        return m.group(0), i + len(m.group(0))
    return s[i], i + 1


def _script(txt, table, mark):
    if txt and all(c in table for c in txt):
        return ''.join(table[c] for c in txt)
    return mark + ('(' + txt + ')' if len(txt) > 1 else txt)


def tex_plain(s):
    s = s.replace('\\|', '‖')  # \| (a norm) -> ‖  (Dec 14 2026)
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            m = re.match(r'\\([A-Za-z]+)', s[i:])
            if not m:
                nxt = s[i + 1:i + 2]
                if nxt in SPACES:
                    out.append(' ')
                elif nxt in '{}%&#_$':
                    out.append(nxt)
                elif nxt == '\\':
                    out.append(' ')
                i += 2
                continue
            name = m.group(1)
            i += len(m.group(0))
            if name == 'frac' or name == 'dfrac' or name == 'tfrac':
                a, i = _arg(s, i)
                b, i = _arg(s, i)
                a, b = tex_plain(a), tex_plain(b)
                if re.fullmatch(r'[d∂]', a) and b[:1] in 'd∂':
                    out.append(a + '/' + b + ' ')   # a derivative: d/dx
                else:
                    wrap = lambda t: t if len(t) == 1 or re.fullmatch(r'\d+(\.\d+)?', t) else '(' + t + ')'
                    out.append(wrap(a) + '/' + wrap(b))
            elif name == 'sqrt':
                if i < len(s) and s[i] == '[':
                    j = s.index(']', i)
                    n = tex_plain(s[i + 1:j]); i = j + 1
                    a, i = _arg(s, i)
                    out.append(_script(n, SUP, '^') + '√(' + tex_plain(a) + ')')
                else:
                    a, i = _arg(s, i)
                    out.append('√(' + tex_plain(a) + ')')
            elif name in ('text', 'mathrm', 'mathbf', 'mathit', 'operatorname', 'textbf', 'mathbb', 'mathcal', 'boldsymbol', 'bm', 'mbox'):
                a, i = _arg(s, i)
                out.append(tex_plain(a) if name != 'text' and name != 'mbox' and name != 'textbf' else re.sub(r'\s+', ' ', a))
            elif name in ACCENT:
                a, i = _arg(s, i)
                t = tex_plain(a)
                out.append((t[0] + ACCENT[name] + t[1:]) if t else '')
            elif name in ('left', 'right', 'big', 'Big', 'bigg', 'Bigg', 'displaystyle', 'textstyle', 'limits', 'nolimits'):
                if name in ('left', 'right', 'big', 'Big', 'bigg', 'Bigg') and i < len(s) and s[i] == '.':
                    i += 1
            elif name in ('quad', 'qquad', 'space', 'enspace'):
                out.append('  ')
            elif name in GREEK:
                out.append(GREEK[name])
            elif name in FUNCS:
                out.append(name + (' ' if i < len(s) and s[i] not in ' _^({' else ''))
            elif name in SYMS:
                out.append(SYMS[name])
            elif name == 'overline' or name == 'underline':
                a, i = _arg(s, i)
                out.append(tex_plain(a))
            elif name == 'begin' or name == 'end':
                _, i = _arg(s, i)
            else:
                out.append(name)
            continue
        if c in '^_':
            a, i = _arg(s, i + 1)
            t = tex_plain(a)
            out.append(_script(t, SUP if c == '^' else SUB, c))
            continue
        if c in '{}':
            i += 1
            continue
        if c == '~':
            out.append(' ')
            i += 1
            continue
        out.append(c)
        i += 1
    r = ''.join(out)
    r = r.replace('lim_(', 'lim (')
    r = re.sub(r'[ \t]*\n[ \t]*', ' ', r)
    r = re.sub(r' {2,}', '  ' if '  ' in r and 'quad' in s else ' ', r)
    r = re.sub(r'\s*,\s*(?=\S)', ', ', r)
    return r.strip()
