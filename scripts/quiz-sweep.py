#!/usr/bin/env python3
"""Quiz shuffle sweep: every question in every course bank, in every language (board #871, standing rule of Dec 28 2026).

    python3 scripts/quiz-sweep.py            list what still needs a person's eye; exits 1 if there is any
    python3 scripts/quiz-sweep.py --all      list the items already reviewed too
    python3 scripts/quiz-sweep.py --accept   record everything listed as reviewed (only after reading each one)

The quiz app shuffles the questions, so each one must stand alone. Three tests look for signs that one does not:
  words    it points outside itself: "that beam", "…and", "the last question", "Example 3.1", "this unit"
  numbers  the right answer holds a number but the question holds none
  lost     a translation holds fewer numbers than the English question
A hit is only a suspicion: "At the same speed, doubling the radius…" is a complete question. Hits that a person has read and accepted are kept in
scripts/quiz-sweep-reviewed.json, by the text of the question, so a changed question comes up again."""
import collections
import glob
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEEN = os.path.join(ROOT, 'scripts/quiz-sweep-reviewed.json')
NOUN = 'airplane|aircraft|glider|circuit|beam|wall|orbit|satellite|system|plate|car|ball|tank|engine|rod|section|rocket|wing|flight|disk|loop|spring|train|stone|proton|oscillation|cylinder|jet|collision|contact|launch|energy|frequency|region|point|reactor|pipe|sample|test|column|bar|shaft|wheel'
WORDS = {
    'en': r'^\W*(and|so|but|then|which)\b|^…|\b(last|previous|above|earlier|preceding|next|following) (question|item|problem|example|result|answer)|\b(Example|Try it|Lab|Problem|Practice|Figure|Table|Unit)\s?\d[\d.]*'
          r'|(?i:\b(this unit|on this page|this page|see unit|asks you to|our \w+(-\w+)* calculator))\b|\b(Try it|in the unit|the unit’s|same (numbers|values|data|setting|launch|setup|case|conditions|function|slices))\b|\bthis (' + NOUN + r')\b|^(That|Those|These|Its|Their|It|They|He|She)\b'
          r'|^(In|For|With|At|On|If|What|How|Is|Does|From|Outside|Inside|Under|Near|Using) (that|those|these|this|the same)\b|\bof (that|those) \w+|\bthat (same )?(' + NOUN + r')\b|\bin these formulas\b',
    'fr': r'^\W*(et|donc|mais|puis)\b|^…|\b(question|exemple|problème) (précédente?|suivante?)|(?i:\b(exemple|labo|unité|figure|tableau)) ?\d|\b[Ll]’exemple…|^Exemple d|« À vous »|(cette|la) page\b|cette unité|^(Ce|Cette|Cet|Ces|Son|Sa|Ses|Il|Elle|Ils|Elles)\b|-ci\b|\bde (ce|cette|ces|cet) \w+',
    'es': r'^\W*(y|así que|pero) |^…|\b(pregunta|ejemplo|problema) anterior|(?i:\b(ejemplo|unidad|figura|tabla|laboratorio)) ?\d|^Ejemplo de|\bdel ejemplo…|«Tu turno»|(esta|la) página|esta unidad|^(Ese|Esa|Esos|Esas|Este|Esta|Estos|Estas|Su|Sus)\b|\b(ese|esa|esos|esas) \w+',
    'it': r'^\W*(e|quindi|ma) |^…|\b(domanda|esempio|problema) precedente|(?i:\b(esempio|unità|figura|tabella|laboratorio)) ?\d|^Esempio d|\bdell’esempio…|«Prova tu»|(questa|la) pagina|questa unità|^(Quel|Quella|Quello|Quell’|Quei|Quelle|Questo|Questa|Il suo|La sua)\b|\b(?!(?:quella|quello|quelle|quei) (?:di|del|dei|della|delle|a|al|da|in|più|che|statica|reale|totale|ideale|normale|minore|maggiore|uscente|entrante|finale|laminare|esatta|fredda|calda|originale|superiore|inferiore|piccolo|semplice)\b)(quel|quella|quello|quei|quelle|quegli) \w+|\bquell’\w+',
    'ar': r'^\W*…|السؤال السابق|(المثال|مثال|الوحدة|الجدول|الشكل) ?\d|«جرّب بنفسك»|هذه الصفحة|هذه الوحدة|(ذلك|تلك|أولئك) ',
    'he': r'^\W*…|השאלה הקודמת|(דוגמה|יחידה|טבלה|איור|מעבדה) ?\d|״נסו בעצמכם״|בעמוד הזה|ביחידה הזאת|(הזה|הזאת|הזו|האלה|הללו|ההוא|ההיא)(?!\w)'}
ORDER = 'en fr es ar it he'.split()
# Courses whose English bank was rewritten while the translations still hold the bank before it: question N is not the same question in both.
# Every test still runs on every translation; it is compared with the English it was translated from, kept in the file named here.
# When the new translations land, delete the file and the line.
BEFORE = {'aero101': 'scripts/courses/aero101_plus/bank_en_before.json'}


def bare(t):
    return re.sub('[\u2066-\u2069\u200e\u200f]|<[^>]+>', '', t)


def numbers(t):
    t = re.sub(r'(?<=\d)[\u202f\u00a0 ,.](?=\d{3}(?!\d))', '', bare(t).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')))
    return collections.Counter(float(x) for x in re.findall(r'\d+(?:\.\d+)?', re.sub(r'(?<=\d),(?=\d)', '.', t)))


def right(x):
    if x['type'] == 'tf':
        return ''
    return bare(x['opts'][x['ok']]) if 'opts' in x else str(x.get('ok', ''))


def sweep():
    count, hits = collections.Counter(), []
    for f in sorted(glob.glob(os.path.join(ROOT, 'assets/courses/*/u*.en.json')), key=lambda f: (f.split(os.sep)[-2], int(re.search(r'u(\d+)\.en', f)[1]))):
        course, unit = f.split(os.sep)[-2], int(re.search(r'u(\d+)\.en', f)[1])
        bank = {lang: json.load(open(f.replace('.en.json', f'.{lang}.json'), encoding='utf-8'))['quiz'] for lang in ORDER if os.path.exists(f.replace('.en.json', f'.{lang}.json'))}
        source = json.load(open(os.path.join(ROOT, BEFORE[course]), encoding='utf-8'))['quiz'][f'u{unit}'] if course in BEFORE else bank['en']   # what the translations translate
        for lang, quiz in bank.items():
            count[course, lang] += len(quiz)
            for i, x in enumerate(quiz, 1):
                q, why = bare(x['q']), []
                if re.search(WORDS[lang], q):
                    why.append('words')
                if re.search(r'\d', right(x)) and not re.search(r'\d', re.sub('[₀-₉]', '', q)):
                    # a translation of an English question that gives the same number is read once, in English
                    e = source[i - 1] if lang != 'en' and i <= len(source) else None
                    if not (e and numbers(right(e)) == numbers(right(x)) and not re.search(r'\d', re.sub('[₀-₉]', '', bare(e['q'])))):
                        why.append('numbers')
                if lang != 'en' and i <= len(source) and sum(numbers(x['q']).values()) < sum(numbers(source[i - 1]['q']).values()):
                    why.append('lost')
                if why:
                    hits.append(dict(course=course, unit=unit, n=i, lang=lang, why=why, q=q, key=right(x), id=hashlib.sha256(f'{course} {lang} {q}'.encode()).hexdigest()[:16]))
    return count, hits


def main():
    count, hits = sweep()
    seen = set(json.load(open(SEEN, encoding='utf-8'))['reviewed']) if os.path.exists(SEEN) else set()
    new = [h for h in hits if h['id'] not in seen]
    print(f'{sum(count.values())} questions in {len({c for c, _ in count})} courses: ' + ', '.join(f'{lang} {sum(n for (_, k), n in count.items() if k == lang)}' for lang in ORDER))
    print(f'{len(hits)} pointed out by the tests, {len(hits) - len(new)} read and accepted before, {len(new)} to look at')
    if BEFORE:
        print('Translations compared with the English they were made from, not with the new English bank: ' + ', '.join(sorted(BEFORE)))
    if '--courses' in sys.argv:
        print('| Course | ' + ' | '.join(ORDER) + ' | To look at |\n|---|' + '---|' * 7)
        for c in sorted({c for c, _ in count}):
            print(f'| {c} | ' + ' | '.join(str(count[c, lang] or '–') for lang in ORDER) + f' | {sum(h["course"] == c for h in new)} |')
    for h in hits if '--all' in sys.argv else new:
        if '--quiet' not in sys.argv:
            print(f'{h["course"]} u{h["unit"]} q{h["n"]} {h["lang"]} [{", ".join(h["why"])}] {h["q"]} => {h["key"]}')
    if '--accept' in sys.argv:
        only = [a.split('=', 1)[1].split(',') for a in sys.argv if a.startswith('--except=')]
        keep = seen & {h['id'] for h in hits} | {h['id'] for h in new if not (only and f'{h["course"]}.{h["lang"]}' in only[0])}
        json.dump({'note': 'Questions that scripts/quiz-sweep.py points out and a person has read and accepted as complete on their own.', 'reviewed': sorted(keep)}, open(SEEN, 'w', encoding='utf-8'), indent=1)
        print(f'{len(keep)} recorded as reviewed')
    return 1 if new else 0


if __name__ == '__main__':
    sys.exit(main())
