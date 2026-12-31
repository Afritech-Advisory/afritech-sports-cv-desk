"""Internal wording check (Andrew, 31 Dec 2026, Status Sheet item 68).

No page a customer can open carries our internal working words: the Four Sentences, Gatekeeper, the
stranger test, TSA, DAPI, QA scores, "signed off", "the build stops", or the old form labels
(walk-away line, risk register, risk matrix, fee ceiling and the like), in any language. The check reads every
built page: visible text, picture descriptions, field labels, page descriptions and the messages in
scripts, plus the printed text and tooltips of the PDFs. One hit stops the build.

Normal football wording passes: "Group stage 3", "failed to clear", "signed off the season with a goal",
"walked away with three points". Labels that are also everyday words count only when they stand alone.
Swahili "Eneo la hatari" is the penalty area, so it counts only as the label of a form field.

Run: python3 tools/internal_wording_check.py [root] [--skip dir,dir]
The same file runs on all four sites: tournament desk, CV Desk and MatchIQ (tools/), home site (scripts/).
Its own examples (SELF_TEST) run first every time, so a broken rule stops the build too.
"""
import html, os, pathlib, re, subprocess, sys

# Any case, straight or curly apostrophes, anywhere in the text
PHRASES = [
    r"four sentences", r"quatre phrases", r"quatro frases", r"sentensi nne", r"četiri rečenice",
    r"the build stops", r"build stopped", r"la génération s'arrête si", r"ujenzi wa ukurasa husimama", r"a publicação para se algum",
    r"gate ?keepers?", r"stranger[- ]tests?",
    # "signed off" our way: by someone, on a date, as something, at a score, or with nothing after it.
    # A team that signed off with three points, in style or for the season is football and passes.
    r"signed[- ]off(?= (?:by|as|at|after|before|and)\b| on (?:\d|mon|tue|wed|thu|fri|sat|sun|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)|\s*(?:$|[|.,;:!?)\"]))",
    r"walk-away (?:points?|prices?|conditions?)", r"walk[- ]?away (?:lines?|price|conditions?)",
    r"risk (?:&|and) verification", r"risk registers?", r"risk entr(?:y|ies)",
    r"(?:fee|wage|salary|buy-?out|package|day[- ]rate)[- ]ceilings?",
    r"qa (?:scores?|scoring)",
    r"seuil de retrait", r"registre des risques", r"linha de desistência", r"registro de riscos?",
    r"mstari wa kujiondoa", r"rejista ya hatari", r"ingizo la hatari",
    r"risk matrix", r"risks? ?(?:\(s\))? logged", r"quality review(?:er)? (?:name|date)",
    r"matrice des risques", r"matriz de riscos", r"jedwali la hatari", r"matrica rizika",
    r"nom du contrôleur qualité", r"nome do revisor de qualidade", r"jina la mpitiaji wa ubora", r"ime osobe koja provjerava kvalitetu",
    r"granica za odustajanje", r"popisu? rizika", r"unos rizika",
]
# Capital letters matter: "Qa" and "tsa" are ordinary letters in names and scripts
CAPITALS = [
    r"(?:Afritech)?TSA", r"DAPI",
    r"QA(?:[- ](?:scores?|scored|pass|passed|checks?|checked|pack|gate|reports?|number|results?|status|failures?)|:? \d{2,3})",
    r"(?:score|note|pontuação|alama|ocjena)(?: de| za)? QA",
]
# Only when the whole label is this text (a leading number such as "14." and a "— Finding" part are ignored)
LABELS = {
    "one action", "une seule action", "hatua moja", "uma ação",
    "risk area", "risk areas", "domaine de risque", "área de risco", "područje rizika", "risco",
    "plafond de salaire ou de tarif journalier", "teto de salário ou diária", "kiwango cha juu cha mshahara au malipo ya siku",
    "gornja granica plaće ili dnevnice",
    "plafond d'indemnité de transfert", "plafond salarial", "plafond de rachat de contrat", "plafond de rémunération",
    "teto da taxa de transferência", "teto salarial", "teto da rescisão contratual", "teto de remuneração",
    "kiwango cha juu cha ada", "kiwango cha juu cha mshahara", "kiwango cha juu cha kuvunja mkataba", "kiwango cha juu cha kifurushi",
    "gornja granica odštete", "gornja granica plaće", "gornja granica otkupa ugovora", "gornja granica paketa",
}
SKIP = {".git", ".github", ".claude", "node_modules", "__pycache__", "src", "tools", "scripts", "redesign", "tests", "i18n"}
EXT = {".html", ".htm", ".js", ".json", ".svg", ".vtt", ".srt", ".txt"}

# the penalty area in Swahili: only as the label of a form field
_field = re.compile(r"""(?:<label\b[^>]*>\s*|data-label="(?:[^"]*— )?)Eneo la hatari\s*["<]""", re.I)
_soft = re.compile(r"(?<!\w)(?:" + "|".join(PHRASES) + r")(?!\w)")
_caps = re.compile(r"(?<!\w)(?:" + "|".join(CAPITALS) + r")(?!\w)")
_attr = re.compile(r"""\b(?:alt|title|content|placeholder|aria-label|aria-description|label|summary|data-(?:label|title|text|tip|caption|en|fr|sw|pt|hr))\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
_value = re.compile(r"""\bvalue\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
_inline = re.compile(r"</?(?:a|abbr|b|em|i|mark|small|span|strong|sub|sup|u|wbr|br)\b[^>]*>", re.I)
_data = re.compile(r"data:[\w/+.;=-]+?;base64,[A-Za-z0-9+/=]+")
_blob = re.compile(r"[A-Za-z0-9+/]{200,}={0,2}")
_quoted = re.compile(r'"((?:[^"\\\n]|\\.){2,200})"' + r"|'((?:[^'\\\n]|\\.){2,200})'|`([^`]{2,200})`|>([^<>{}\n]{2,200})<")


def tidy(s):
    s = html.unescape(s)
    s = s.replace("’", "'").replace("‘", "'").replace("‑", "-").replace("\u00ad", "").replace("\u200b", "")
    return re.sub(r"\s+", " ", s).strip()


def script_parts(js):
    js = re.sub(r"/\*.*?\*/", " ", js, flags=re.S)
    js = re.sub(r"(?m)^\s*//.*$", " ", js)
    js = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), js).replace("\\n", " ").replace("\\'", "'").replace("\\/", "/")
    yield js, [next(g for g in m.groups() if g is not None) for m in _quoted.finditer(js)]


def parts(text, kind):
    """(running text, single labels) for each piece of a file that a reader can meet."""
    text = _blob.sub(" ", _data.sub(" ", text))
    if kind in (".js", ".json"):
        yield from script_parts(text)
        return
    if kind in (".vtt", ".srt", ".txt"):
        yield text, text.split("\n")
        return
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<style\b.*?</style>", " ", text, flags=re.S | re.I)
    for m in re.finditer(r"<script\b[^>]*>(.*?)</script>", text, flags=re.S | re.I):
        yield from script_parts(m[1])
    text = re.sub(r"<script\b.*?</script>", " ", text, flags=re.S | re.I)
    labels = []
    for tag in re.findall(r"<[a-zA-Z][^>]*>", text):
        found = _attr.findall(tag) + (_value.findall(tag) if re.match(r"<(?:input|button|option)\b", tag, re.I) else [])
        labels += [a or b for a, b in found]
    yield "\n|\n".join(labels), labels
    nodes = re.split(r"<[^>]*>", text)
    yield re.sub(r"<[^>]*>", " | ", _inline.sub(" ", text)), nodes


def find(text, kind=".html"):
    hits = [("Eneo la hatari", m[0][-60:]) for m in _field.finditer(text)] if kind.startswith(".htm") else []
    for run, labels in parts(text, kind):
        run = tidy(run)
        for rx, s in ((_soft, run.lower()), (_caps, run)):
            hits += [(m[0], run[max(0, m.start() - 45):m.end() + 45]) for m in rx.finditer(s)]
        for raw in labels:
            lab = tidy(raw)
            for bit in lab.split(" — "):
                if re.sub(r"^\d+[A-Z]?\.\s*|\s*(?:\(\D+ \d+\))?\s*[:*]?$", "", bit.strip()).lower() in LABELS:
                    hits.append((bit, lab[:110]))
    return hits


def pdf_text(path):
    """Printed text and tooltips of a PDF; a fillable one is read field by field, accents both western and central European."""
    if "fillable" not in path.name:
        return subprocess.run(["pdftotext", str(path), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    import pikepdf
    out = []
    with pikepdf.open(path) as pdf:
        for page in pdf.pages:
            for args, op in pikepdf.parse_content_stream(page, "Tj TJ"):
                items = args[0] if str(op) == "TJ" else [args[0]]
                raw = b"".join(bytes(x) for x in items if isinstance(x, pikepdf.String))
                out += [raw.decode(c, "replace") for c in ("cp1252", "cp1250")]
            for a in page.get("/Annots", []):
                if "/TU" in a:
                    out.append(re.sub(r" \(\D+ \d+\)$", "", str(a.TU)))
    return "\n".join(out)


SELF_TEST = {
    True: ["<h2><small>The Four Sentences</small>Brief</h2>", "<h2>Les Quatre Phrases</h2>", "<h2>As Quatro Frases</h2>", "<h2>Sentensi Nne</h2>",
           "<p>checked; the build stops if any figure disagrees</p>", "<p>la g&eacute;n&eacute;ration s&rsquo;arr&ecirc;te si un seul chiffre diverge</p>",
           "<label>Walk-away line</label>", "<span>Risk &amp; Verification Register</span>", '<input data-label="Risk entry — Finding">',
           '<input data-label="Risk entry — Risk Area">', "<label>Risk Area</label>", "<label>Fee ceiling</label>", "<label>Wage ceiling</label>",
           "<label>Eneo la hatari</label>", '<input data-label="Jambo — Eneo la hatari">',
           "<label>Salary or day-rate ceiling</label>", "<label>Plafond de salaire ou de tarif journalier</label>", "<label>Teto de salário ou diária</label>",
           "<label>Kiwango cha juu cha mshahara au malipo ya siku</label>", "<label>Gornja granica plaće ili dnevnice</label>",
           "<p>walk-away lines</p>", "<p>Walkaway line</p>", "<p>Fee-ceilings</p>", "<th>Risk area (Entry 1)</th>", "<p>stranger-test</p>", "<p>qa score 96</p>",
           "<p>Report signed off after the review</p>", "<p>Status: signed off</p>", "<h2>The Four<br>Sentences</h2>", "<script>x=`Risk Area`</script>", "<label>Plafond salarial</label>", "<span>Unos rizika</span>", "<b>14. Risk area</b>",
           "<div><b>One action</b>Book a briefing.</div>", "<div><b>Hatua moja</b>Weka miadi.</div>", "<h2>Risk matrix</h2>", "<h2>Jedwali la hatari</h2>",
           "<p>2 risk(s) logged as high probability</p>", "<p>No risks logged yet</p>", "<label>Quality reviewer name</label>", "<label>Nom du contrôleur qualité</label>",
           "<p>Gatekeeper 1D</p>", "<p>passes the stranger test</p>", "<p>Afritech-TSA grade</p>", "<p>DAPI</p>", "<p>QA score 96</p>", "<p>QA 96</p>",
           "<p>Signed off by Andrew</p>", '<script>var t={"en":"Walk-away line"}</script>',
           '<script>x="S\\u00e9uil"; y="Seuil de retrait"</script>', '<img alt="Four Sentences card">', '<meta name="description" content="QA report">'],
    False: ["<p>Group stage 3</p>", "<p>He failed to clear the corner</p>", "<p>Nigeria signed off the season with a goal</p>",
            "<p>They signed off in style</p>", "<p>signed off with three points</p>", "<p>signed off with a 2-1 loss</p>",
            "<p>signed off their World Cup with bronze</p>", "<p>They walk away point clear</p>", "<th>Eneo la hatari</th>", "<p>signed off their campaign</p>", "<p>Sundowns walk away with three points</p>",
            "<p>He found space in the risk area behind the full-back</p>", "<p>Mpira ndani ya eneo la hatari dakika ya 12</p>",
            "<p>Future ceiling band</p>", "<p>Qatar (QA) hosted</p>", "<script>var QA=1,qa=2,tsa=3;</script>", "<p>Le plafond salarial de la ligue</p>",
            '<input name="coach_risk_entry_1" data-label="Area">', "<p>The keeper stayed on his line</p>", "<style>.gatekeeper{}</style>",
            "<!-- Gatekeeper 1D --><p>Results</p>", "<p>Points to check</p>", "<p>One action from the captain changed the game</p>", "<p>Hatua moja mbele</p>",
            "<b>Next step</b>", "<p>He took a risk and logged 90 minutes</p>", "<label>Checked by (name)</label>", "<p>Fee you have in mind</p>", "<table><tr><td>Risk</td><td>Area</td></tr></table>"],
}


def self_test():
    wrong = [("missed", s) for s in SELF_TEST[True] if not find(s)] + [("wrongly flagged", s) for s in SELF_TEST[False] if find(s)]
    if wrong:
        sys.exit("internal wording check: its own examples fail:\n" + "\n".join(f"  {a}: {b}" for a, b in wrong))


def main():
    self_test()
    args = sys.argv[1:]
    skip = set(SKIP)
    if "--skip" in args:
        i = args.index("--skip")
        skip |= set(args[i + 1].split(","))
        del args[i:i + 2]
    root = pathlib.Path(args[0] if args else pathlib.Path(__file__).resolve().parent.parent).resolve()
    bad, pages, pdfs, unread = [], 0, 0, 0
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in skip)
        for name in sorted(files):
            p = pathlib.Path(folder) / name
            kind = p.suffix.lower()
            if kind in EXT:
                pages += 1
                hits = find(p.read_text(encoding="utf-8", errors="ignore"), kind)
            elif kind == ".pdf":
                try:
                    hits = find(pdf_text(p), ".txt")
                    pdfs += 1
                except (ImportError, FileNotFoundError):
                    unread += 1
                    continue
            else:
                continue
            bad += [(p.relative_to(root), w, " ".join(c.split())) for w, c in hits]
    if unread:
        print(f"internal wording check: {unread} PDF(s) not read here (fillable ones need pikepdf, the others need pdftotext)")
    if bad:
        print(f"internal wording check FAILED: {len(bad)} place(s) a customer could read")
        for p, w, c in bad[:60]:
            print(f"  {p}: “{w}” in “…{c}…”")
        sys.exit(1)
    print(f"internal wording check passed: {pages} files, {pdfs} PDFs")


if __name__ == "__main__":
    main()
