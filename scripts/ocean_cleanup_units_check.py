#!/usr/bin/env python3
"""TOC-002: The Ocean Cleanup's removed trash is mass, never distance."""
import argparse
import csv
from html.parser import HTMLParser
import html
import io
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.parse
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LEDGER = "data/teacher-sheets/corrections-ledger.json"
ID = "TOC-002"
SEP = r"[\s_\-]+"
GROUPED_65M = r"65(?:[,\.\s\u00a0]?000){2}" + SEP
SIXTY_FIVE = {
 "it": r"(?:sessantacinque|sessanta[\s\-]+cinque|65)" + SEP + r"milioni" + SEP + r"di" + SEP,
 "en": r"(?:sixty" + SEP + r"five|65)" + SEP + r"(?:million|m)" + SEP,
 "es": r"(?:sesenta" + SEP + r"y" + SEP + r"cinco|65)" + SEP + r"millones" + SEP + r"(?:de" + SEP + r")?",
 "fr": r"(?:soixante" + SEP + r"cinq|65)" + SEP + r"millions" + SEP + r"(?:de" + SEP + r")?",
 "he": r"(?:שישים\s+וחמישה|חמישה\s+ושישים|65)" + SEP + r"מיליון" + SEP,
 "ar": r"(?:خمسة\s+وست(?:ون|ين)|65)" + SEP + r"(?:مليون|ملايين)" + SEP + r"(?:من\s+ال?)?",
 "grouped": GROUPED_65M + r"(?:(?:di|de|of|du|من\s+ال?)\s+)?",
}
ALL_DIST = "(?:" + "|".join([
 r"chilometr(?:i|o)", r"kilometr(?:i|o)", r"kilomet(?:er|re)s?",
 r"kil[oó]metros?", r"kilom[eè]tres?", r"km",
 r"קילומטר(?:ים)?", r"ק[״\"']?מ", r"كيلومتر(?:ات)?", r"كم",
]) + r")(?!\w)"

PATTERNS = [
 re.compile(r"(?<!\d)" + prefix + ALL_DIST, re.I)
 for prefix in SIXTY_FIVE.values()
]
PATTERNS.append(re.compile(r"(?<!\d)65\s*\+?\s*[m]\+?\s*" + ALL_DIST, re.I))

# Also catch the same mistake with another quantity when the immediate context
# describes the mass of trash removed by The Ocean Cleanup.
OTHER_AMOUNT = re.compile(
 r"(?:(?:\d+(?:[.,]\d+)?|seventy|settanta)" + SEP +
 r"(?:milioni" + SEP + r"di|million|millions" + SEP + r"de|millones" + SEP + r"de|مليون|מיליון)|"
 r"\d{1,3}(?:[,\.\s\u00a0]?000){2})" + SEP +
 ALL_DIST, re.I)
WASTE_AFTER = re.compile(
 r"^" + SEP + r"(?:(?:di|de|of|du)\s+)?"
 r"(?:rifiuti|plastica|trash|waste|plastic|basura|plástico|déchets|plastique|نفايات|النفايات|بلاستيك|פסולת|פלסטיק)", re.I)

# Context terms identifying Ocean Cleanup / aquatic waste removal claims so
# unrelated legitimate distances (e.g. spacecraft distances) are never flagged.
TOC_CONTEXT = re.compile(
 r"(?:ocean\s*cleanup|theoceancleanup|interceptor|"
 r"rifiuti|plastica|trash|waste|plastic|basura|plástico|déchets|plastique|"
 r"نفايات|بلاستيك|פסולת|פלסטיק|"
 r"aquatic|acquatic|acuátic|aquatique|مائية|מימיים|"
 r"sixty[-\s]+five[-\s]+million[-\s]+kilograms|fact-sixty-five|fact-sessantacinque|"
 r"kilograms?|chilogramm|kilogramos?|kilogrammes?|كيلوغرام|קילוגרם)",
 re.I,
)

TITLES = {
 "en": "Sixty-Five Million Kilograms",
 "it": "Sessantacinque milioni di chilogrammi",
 "es": "Sesenta y cinco millones de kilogramos",
 "fr": "Soixante-cinq millions de kilogrammes",
 "ar": "خمسة وستون مليون كيلوغرام",
 "he": "שישים וחמישה מיליון קילוגרם",
}
BODY = {
 "en": "65 million kilograms",
 "it": "65 milioni di chilogrammi",
 "es": "65 millones de kilogramos",
 "fr": "65 millions de kilogrammes",
 "ar": "65 مليون كيلوغرام",
 "he": "65 מיליון קילוגרם",
}
COMBINED = re.compile("|".join("(?:"+p.pattern+")" for p in PATTERNS), re.I)
OFFICE = {".docx", ".xlsx", ".pptx", ".odt", ".epub", ".zip"}

# Inline formatting tags may split a single word (e.g. kilo<b>meters</b>);
# strip them without inserting a space. Structural block tags separate paragraphs.
INLINE_TAG = re.compile(
 r"</?(?:b|strong|em|i|u|s|span|bdi|bdo|a|font|small|mark|sub|sup|code|abbr)\b[^<>]{0,300}>",
 re.I,
)
CONTAINER_TAG = re.compile(r"</?(?:div|section|article|li|td|th|tr|header|footer|aside|main|nav|blockquote|figure|table|ul|ol|dl|hr)\b[^<>]{0,300}>", re.I)
HEADING_OPEN = re.compile(r"<h[1-6]\b[^<>]{0,300}>", re.I)
HEADING_CLOSE = re.compile(r"</h[1-6]>", re.I)
PARA_TAG = re.compile(r"</?(?:p|br|dd|dt|caption)\b[^<>]{0,300}>", re.I)
MEDIA_TAG = re.compile(r"</?(?:picture|source|img|svg|path|button|textarea)\b[^<>]{0,1200}>", re.I)

def strip_tags(s):
 s = INLINE_TAG.sub("", s)
 s = MEDIA_TAG.sub("", s)
 s = CONTAINER_TAG.sub("\x1d", s)
 s = HEADING_OPEN.sub("\n\x1e", s)
 s = HEADING_CLOSE.sub("\n", s)
 s = PARA_TAG.sub("\n", s)
 return s

def normalize(s):
 if "\\u" in s:
  s = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), s)
 if "%" in s:
  s = urllib.parse.unquote(s)
 if "&" in s:
  s = html.unescape(s)
 s = unicodedata.normalize("NFC", s)
 s = s.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"))
 s = re.sub("[\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff\u061c]", "", s)
 if "<" in s:
  s = strip_tags(s)
 return s

LITERAL_DIST = re.compile(
 r"chilometr|kilomet|kil[oó]metr|kilom[eè]tr|km|קילומטר|ק[״\"']?מ|كيلومتر|كم", re.I)

DIST_WORDS = (
 "chilometr", "kilomet", "kilómetr", "kilomètr", "km",
 "קילומטר", "ק״מ", 'ק"מ', "كيلومتر", "كم",
)
ENCODED = re.compile(r"\\u([0-9a-fA-F]{4})")
PERCENT_RUN = re.compile(r"(?:%[0-9A-Fa-f]{2})+")
PERCENT_MARKER = re.compile(
 r"%(?:63|43)(?:h|%68)|%(?:6b|4b)(?:i|m|%69|%6d)|"
 r"%(?:d7)(?:%a7|%90)|%(?:d9)(?:%83)", re.I)

DIGIT_TRANS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
TRAVEL = re.compile(
 r"(?:travel+ed|travels|traveling|travelling|journey|distance|from earth|"
 r"dalla terra|desde la tierra|de la terre|من الأرض|מכדור הארץ)",
 re.I,
)
MASS_PRED = re.compile(
 r"(?:removed|collect(?:ed|s)|intercept(?:ed|s)|recover(?:ed|s)|caught|"
 r"rimosso|rimossi|recogid|récupér|أزال|הסיר)",
 re.I,
)
NEGATED_MASS = re.compile(r"not a mass|non una massa|no una masa|pas une masse", re.I)

def candidates(text):
 s = text
 if "\\u" in s:
  s = ENCODED.sub(lambda m: chr(int(m.group(1), 16)), s)
 if "&#" in s:
  s = html.unescape(s)
 elif "&nbsp;" in s:
  s = s.replace("&nbsp;", " ")
 if "%" in s and PERCENT_MARKER.search(s):
  s = PERCENT_RUN.sub(lambda m: urllib.parse.unquote(m.group()), s)
 # Normalize Unicode digits before any numeral or unit discovery.
 s = s.translate(DIGIT_TRANS)
 if "<" in s:
  s = strip_tags(s)
 return s

class CardParser(HTMLParser):
 """Collect text of each article/section and each card-like div."""
 def __init__(self):
  super().__init__(convert_charrefs=True)
  self.stack = []
  self.cards = []
 def handle_starttag(self, tag, attrs):
  classes = " ".join(v for k, v in attrs if k == "class" and v)
  is_card = tag in {"article", "section"} or (tag == "div" and "card" in classes)
  self.stack.append([tag, is_card, []])
 def handle_endtag(self, tag):
  if not self.stack:
   return
  node = self.stack.pop()
  text = " ".join(node[2])
  if node[1] and text.strip():
   self.cards.append(text)
  if self.stack:
   self.stack[-1][2].append(text)
 def handle_data(self, data):
  if self.stack:
   self.stack[-1][2].append(data)
  elif data.strip():
   self.cards.append(data)

def card_texts(text):
 if "<" not in text:
  return []
 parser = CardParser()
 try:
  parser.feed(text)
  parser.close()
 except Exception:
  return []
 return parser.cards

def distance_matches(s):
 low = s.lower()
 if len(low) != len(s):
  yield from LITERAL_DIST.finditer(s)
  return
 positions = []
 for word in DIST_WORDS:
  i = low.find(word)
  while i != -1:
   prev = low[max(0, i-70):i]
   if ("mil" in prev or "000" in prev or "m" in prev[-8:] or "مليون" in prev or "ملايين" in prev or "מיליון" in prev):
    positions.append(i)
   i = low.find(word, i+len(word))
 for i in sorted(set(positions)):
  m = LITERAL_DIST.match(s, i)
  if m:
   yield m

def block_context(chunk, start, end):
 c_start = chunk.rfind("\x1d", 0, start)
 c_start = 0 if c_start == -1 else c_start + 1
 c_end = chunk.find("\x1d", end)
 c_end = len(chunk) if c_end == -1 else c_end
 line_start = chunk.rfind("\n", c_start, start)
 line_start = c_start if line_start == -1 else line_start + 1
 line_end = chunk.find("\n", end, c_end)
 line_end = c_end if line_end == -1 else line_end
 ctx_start, ctx_end = line_start, line_end
 # Associate a heading with its own card/body context inside the same container (stopping at the next heading or container break).
 if chunk[line_start:line_start + 1] == "\x1e":
  next_h = chunk.find("\x1e", line_end, c_end)
  ctx_end = c_end if next_h == -1 else next_h
 else:
  prev = line_start - 1
  while prev >= c_start and chunk[prev] in "\n\r ":
   prev -= 1
  if prev >= c_start:
   prev_start = chunk.rfind("\n", c_start, prev)
   prev_start = c_start if prev_start == -1 else prev_start + 1
   if chunk[prev_start:prev_start + 1] == "\x1e":
    ctx_start = prev_start
 return chunk[max(ctx_start, start - 320):min(ctx_end, end + 320)]

def _sentence(chunk, start, end):
 left = max(chunk.rfind(".", 0, start), chunk.rfind("!", 0, start), chunk.rfind("?", 0, start), chunk.rfind("\n", 0, start))
 right_candidates = [i for i in (chunk.find(".", end), chunk.find("!", end), chunk.find("?", end), chunk.find("\n", end)) if i != -1]
 right = min(right_candidates) if right_candidates else len(chunk)
 return chunk[left + 1:right]

def _travel_not_mass(chunk, start, end):
 sentence = _sentence(chunk, start, end)
 if NEGATED_MASS.search(sentence) and TRAVEL.search(sentence):
  return True
 return bool(TRAVEL.search(sentence)) and not MASS_PRED.search(sentence)

def _scan_chunk(chunk, found):
 for m in COMBINED.finditer(chunk):
  if _travel_not_mass(chunk, m.start(), m.end()):
   continue
  if TOC_CONTEXT.search(block_context(chunk, m.start(), m.end())):
   found.append(m.group(0))
 for m in OTHER_AMOUNT.finditer(chunk):
  after = chunk[m.end():m.end()+50]
  if WASTE_AFTER.match(after):
   context = block_context(chunk, m.start(), m.end()).lower()
   if "ocean cleanup" in context or "theoceancleanup" in context:
    found.append(m.group(0))

def violations(text):
 found = []
 # Nested cards keep heading and body together. Scan each card as one unit.
 for card in card_texts(text):
  card_norm = normalize(candidates(card) if "<" in card else card.translate(DIGIT_TRANS))
  _scan_chunk(card_norm, found)
 s = candidates(text)
 last_end = -1
 for a in distance_matches(s):
  if a.start() < last_end:
   continue
  previous = s[max(0, a.start()-100):a.start()].lower()
  if (
   "mil" not in previous and "000" not in previous
   and "مليون" not in previous and "ملايين" not in previous
   and "מיליון" not in previous and "m" not in previous
  ):
   continue
  left = max(0, a.start()-500)
  right = min(len(s), a.end()+300)
  chunk = normalize(s[left:right])
  last_end = a.end()+150
  _scan_chunk(chunk, found)
 return list(dict.fromkeys(found))

def pdf_text(data):
 if not shutil.which("pdftotext"):
  raise RuntimeError("pdftotext is required")
 r = subprocess.run(["pdftotext", "-", "-"], input=data, capture_output=True, timeout=60)
 if r.returncode:
  raise RuntimeError("cannot extract PDF: " + r.stderr.decode("utf8", "replace").strip())
 return r.stdout.decode("utf8", "replace")

def extract(name, data):
 ext = Path(name).suffix.lower()
 if ext == ".pdf":
  return pdf_text(data)
 if ext in OFFICE:
  chunks = []
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   for n in z.namelist():
    low = Path(n).suffix.lower()
    if low in OFFICE or low == ".pdf":
     chunks.append(extract(n, z.read(n)))
    elif low in {".xml", ".txt", ".csv", ".json", ".html", ".htm", ".xhtml", ".js", ".md", ".rels"}:
     t = z.read(n).decode("utf8", "replace")
     if low in {".xml", ".rels"}:
      t = re.sub(r"</(?:w:p|a:p|row|si)>", "\n", t)
      t = re.sub(r"<[^<>]{0,1000}>", "", t)
     chunks.append(t)
  return "\n".join(chunks)
 if b"\0" in data[:1024]:
  return None
 try:
  return data.decode("utf8")
 except UnicodeDecodeError:
  return None

def prefix(lang):
 return "" if lang == "en" else lang + "/"

def required_paths():
 paths = []
 for l in TITLES:
  p = prefix(l)
  paths += [p+"Amazing_Facts.html", p+"Myth_or_Fact_Arcade.html", f"assets/data/export/facts.{l}.csv"]
  if l != "en":
   paths.append(f"i18n/{l}.json")
 return paths

class ScriptParser(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=False)
  self.scripts = []
  self.current = None
 def handle_starttag(self, tag, attrs):
  if tag == "script":
   self.current = []
 def handle_data(self, data):
  if self.current is not None:
   self.current.append(data)
 def handle_endtag(self, tag):
  if tag == "script" and self.current is not None:
   self.scripts.append("".join(self.current))
   self.current = None

def arcade_items(s):
 items = []
 def walk(x):
  if isinstance(x, dict):
   if "c" in x and "e" in x:
    items.append(x)
   for v in x.values():
    walk(v)
  elif isinstance(x, list):
   for v in x:
    walk(v)
 parser = ScriptParser()
 parser.feed(s)
 parser.close()
 for script in parser.scripts:
  try:
   walk(json.loads(script))
  except (ValueError, TypeError):
   continue
 return items

def check(root):
 root = Path(root)
 errors = []
 def fail(msg):
  errors.append(f"{ID}: {msg}")
 try:
  ledger = json.loads((root/LEDGER).read_text(encoding="utf8"))
  entries = [e for e in ledger["entries"] if e.get("id") == ID]
  if len(entries) != 1:
   fail("missing or duplicate ledger entry")
  else:
   e = entries[0]
   for key in ("wrong_value", "correct_value", "wrong_patterns", "fixed_patterns", "copies", "test"):
    if not e.get(key):
     fail(f"ledger entry missing {key}")
   test = e.get("test", "")
   if not test or not (root/test.split("::")[0]).is_file():
    fail("ledger regression test is missing")
 except (OSError, ValueError, KeyError, TypeError, AttributeError) as ex:
  fail(f"cannot read ledger: {ex}")

 for l in TITLES:
  p = prefix(l)
  af, ar, cs = p+"Amazing_Facts.html", p+"Myth_or_Fact_Arcade.html", f"assets/data/export/facts.{l}.csv"
  try:
   a = (root/af).read_text(encoding="utf8")
   b = (root/ar).read_text(encoding="utf8")
   with (root/cs).open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
   title = TITLES[l]
   matching = [r for r in rows if r.get("title") == title]
   if len(matching) != 1:
    fail(f"{cs}: expected one row titled {title}")
   else:
    row = matching[0]
    if BODY[l] not in row.get("fact", ""):
     fail(f"{cs}: fact does not state {BODY[l]}")
    anchor = row.get("permalink", "").split("#")[-1]
    card = re.search(r'<div class="w-card" id="' + re.escape(anchor) + r'"[^>]*>(.*?)</div>\s*(?:<div class="w-card"|<!--|</div>)', a, re.S)
    if not anchor or not card:
     fail(f"{af}: card or anchor for CSV permalink is missing")
    else:
     c = card.group(1)
     if f"<h3>{title}</h3>" not in c:
      fail(f"{af}: incorrect card title")
     if BODY[l] not in c:
      fail(f"{af}: card does not state {BODY[l]}")
     if html.escape(title, quote=True) not in re.findall(r'data-dt-title="([^"]*)"', c):
      fail(f"{af}: citation title is missing or incorrect")
     if row.get("permalink") not in html.unescape(c):
      fail(f"{af}: citation link does not match CSV")
    items = [x for x in arcade_items(b) if x.get("h") == "Amazing_Facts.html#"+anchor]
    if len(items) != 1:
     fail(f"{ar}: expected one arcade card linked to the fact")
    elif items[0].get("e") != title or BODY[l] not in items[0].get("c", "") or items[0].get("m") != 0:
     fail(f"{ar}: incorrect title, unit or answer for the fact")
   if l != "en":
    tr = json.loads((root/f"i18n/{l}.json").read_text(encoding="utf8"))
    if tr.get(TITLES["en"]) != title:
     fail(f"i18n/{l}.json: incorrect or missing translation")
  except (OSError, ValueError, KeyError, TypeError, AttributeError) as ex:
   fail(f"{l}: cannot check required copies: {ex}")

 try:
  listing = subprocess.run(
   ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
   cwd=root, capture_output=True, check=True)
  files = sorted(set(x for x in listing.stdout.decode("utf8").split("\0") if x))
  if not files:
   fail("repository file list is empty")
 except (OSError, subprocess.CalledProcessError) as ex:
  fail(f"cannot list repository files: {ex}")
  return errors, 0

 def scan(rel):
  if rel == LEDGER:
   return []
  path = root/rel
  try:
   if path.is_symlink():
    return violations(str(path.readlink()))
   if not path.is_file():
    raise OSError("file is missing")
   data = path.read_bytes()
   text = extract(rel, data)
   if text is None:
    return []
   return violations(text)
  except (OSError, RuntimeError, zipfile.BadZipFile, subprocess.TimeoutExpired) as ex:
   return [f"cannot scan file: {ex}"]

 with ThreadPoolExecutor(max_workers=6) as pool:
  for rel, found in zip(files, pool.map(scan, files)):
   for v in found:
    fail(f"{rel}: {v}")
 return errors, len(files)

def main():
 ap = argparse.ArgumentParser(description=__doc__)
 ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
 args = ap.parse_args()
 errors, count = check(args.root.resolve())
 if errors:
  for e in errors:
   print("FAIL " + e)
  print(f"{ID}: FAIL ({len(errors)} problem(s); {count} files scanned)")
  return 1
 print(f"{ID}: PASS ({count} files scanned; required cards checked in en, ar, es, it, fr, he)")
 return 0

if __name__ == "__main__":
 sys.exit(main())
