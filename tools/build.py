"""Build the CV Desk in English, Français, Português (BR) and Kiswahili.

Run from the repo root after adding or changing any page:   python3 tools/build.py
Then check every translated page in a browser at 390 px:      python3 tools/check_lang.py

1. Stamps the Afritech Sports site bar on every page (same bar as MatchIQ and the Tournament Desk).
2. Desk pages and sample layouts switch language in place: every English text gets a French, Portuguese
   and Kiswahili span, shown by the language buttons.
3. Coach, scout and analyst forms and the player, scout and coach forms in /forms: the English file is the
   source, and the build writes the -fr, -ptbr and -sw copies (the hand-made French and Portuguese forms in
   /forms are kept and only get the translated site bar and the language row).
4. The /forms dashboards carry Kiswahili alongside English, French and Portuguese, and the Kiswahili
   fillable PDFs are made from the English ones (tools/pdf_sw.py).

The build stops if any text has no translation and lists it in i18n/missing-<lang>.txt.
Never publish with missing translations and never ship English inside a translated page.
"""
import json, pathlib, re, sys
from bs4 import BeautifulSoup, NavigableString

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import sitebar, i18n, dashboards, brand7, seo

ALL = ["en", "fr", "pt", "sw"]
# in-place pages and the languages their buttons offer
INPLACE = {
    "index.html": ALL + ["hr"],
    "players/index.html": ALL + ["hr"],
    "coaches/index.html": ALL + ["hr"],
    "scouts/index.html": ALL + ["hr"],
    "analysts/index.html": ALL + ["hr"],
    "coaches/sample-layout/index.html": ALL + ["hr"],
    "scouts/sample-layout/index.html": ALL + ["hr"],
    "analysts/sample-layout/index.html": ALL + ["hr"],
    "forms/index.html": ALL + ["hr"],
    "amini-nshimirimana/index.html": ALL + ["hr"],
    # Juma Issa Abushiri: English, French, Brazilian Portuguese and Kiswahili (Andrew, 26 Dec 2026). Built by make_abushiri.py.
    "juma-abushiri/index.html": ALL,
    # Anwar Suljić plays in Croatia: his profile is in Croatian too (Andrew, 16 Dec 2026)
    "anwar-suljic/index.html": ALL + ["hr"],
    # Alen Suljić's Scout CV is in English and French; its own content switches itself, the build only
    # translates the site bar around it.
    "scouts/alen-suljic/index.html": ["en", "fr"],
    # Anthony Mwangi Muthee's Coach CV, the first coach on the desk, in all four languages.
    "coaches/anthony-mwangi-muthee/index.html": ALL + ["hr"],
}
# English forms whose -fr, -ptbr and -sw copies the build writes
GENERATED = ["coaches/coach-cv.html", "coaches/coach-assessment.html",
             "scouts/scout-cv.html", "scouts/scout-assessment.html",
             "analysts/analyst-cv.html", "analysts/analyst-assessment.html"]
# English forms in /forms: the build writes the Kiswahili copy; French and Portuguese are hand-made
LEGACY = ["forms/player.html", "forms/scout.html", "forms/coach.html", "forms/coach-hire.html"]
DASHBOARDS = ["forms/player-dashboard.html", "forms/scout-dashboard.html", "forms/coach-dashboard.html"]
# pages that switch their own content (no per-language copies written) and English-only pages, for sitemap.xml
OWN_LANGS = ["scouts/alen-suljic/index.html"]
SINGLE = []
TRS = {}
# pages with no translation (published English CVs and player profiles): site bar only
VARIANTS = set(GENERATED) | set(LEGACY)


def rel(p):
    return p.relative_to(ROOT).as_posix()


def write(path, html):
    p = ROOT / path
    html = brand7.apply(html)  # one look on every page, applied last
    old = p.read_text(encoding="utf-8") if p.exists() else None
    if old != html:
        p.write_text(html, encoding="utf-8")
        return 1
    return 0


def js_map(tables, code):
    return tables[code].get("__js__", {})


def translate_bar(html, tr):
    """Hand-made French and Portuguese forms: translate only the site bar."""
    a = html.find("<!-- afs-bar:start -->")
    b = html.find("<!-- afs-bar:end -->")
    if a < 0 or b < 0:
        return html
    soup = BeautifulSoup(html[a:b], "html.parser")
    for s in list(i18n.texts(soup)):
        lead = s[: len(s) - len(s.lstrip())]
        trail = s[len(s.rstrip()):]
        s.replace_with(NavigableString(lead + tr(s) + trail))
    return html[:a] + str(soup) + html[b:]


def main():
    # "Seen in match" strip on player pages that have a key frame (data/seen-in-match.json; none: no change)
    import seen_in_match
    seen_in_match.apply()
    tables, keep = i18n.load_tables()
    trs = {c: i18n.Tr(c, tables[c], keep) for c in ("fr", "pt", "sw")}
    hrf = i18n.I18N / "hr.json"
    tables["hr"] = json.loads(hrf.read_text()) if hrf.exists() else {}
    trs["hr"] = i18n.Tr("hr", tables["hr"], keep)
    TRS.update(trs)
    lang_copies = seo.copy_files(sys.modules[__name__])
    changed = 0
    generated_out = {g.replace(".html", suf + ".html") for g in GENERATED + LEGACY for c, _, _, suf in i18n.OTHER} | {g.replace(".html", "-hr.html") for g in i18n.HR_FORMS}
    # 1. site bar on every English or hand-made page (generated copies get theirs from the English source)
    for f in sorted(ROOT.rglob("*.html")):
        r = rel(f)
        if ".git" in f.parts or (r in generated_out and r not in hand_made()) or r in INPLACE or r in GENERATED + LEGACY or r in hand_made() or r in DASHBOARDS or r in lang_copies or r.startswith("google"):
            continue
        html = f.read_text(encoding="utf-8")
        new = sitebar.inject(html, "cv", "cv")
        changed += write(r, new)
    # 2. in-place pages
    for page, codes in INPLACE.items():
        html = sitebar.inject(seo.clean((ROOT / page).read_text(encoding="utf-8")), "cv", "cv")
        changed += write(page, i18n.expand_inplace(html, codes, trs, VARIANTS, page))
    # 3. generated forms
    for src in GENERATED + LEGACY:
        html = sitebar.inject(seo.clean((ROOT / src).read_text(encoding="utf-8")), "cv", "cv")
        base = pathlib.PurePosixPath(src).stem
        # the English form gets the language row too
        changed += write(src, i18n.add_lang_row(html, base, "en", src))
        for c, _, _, suf in i18n.OTHER + (i18n.IP_EXTRA if src in i18n.HR_FORMS else []):
            out = src.replace(".html", suf + ".html")
            if out in hand_made():
                hm = sitebar.inject(seo.clean((ROOT / out).read_text(encoding="utf-8")), "cv", "cv")
                hm = translate_bar(hm, trs[c])
                changed += write(out, i18n.add_lang_row(hm, base, c, src))
                continue
            page = i18n.translate_mono(html, c, trs[c], js_map(tables, c), base, VARIANTS, src)
            if out == "scouts/scout-assessment-hr.html":  # here the fee is the scout's own pay, not a transfer fee
                page = page.replace("Odšteta koju imate na umu", "Naknada koju imate na umu")
            changed += write(out, page)
    # 4. dashboards
    for d in DASHBOARDS:
        html = sitebar.inject((ROOT / d).read_text(encoding="utf-8"), "cv", "cv")
        changed += write(d, dashboards.add_kiswahili(html, trs["sw"], trs))
    # 5. one address per language, search tags and sitemap.xml
    changed += seo.main(sys.modules[__name__])
    report = {}
    for c, tr in trs.items():
        mf = i18n.I18N / f"missing-{c}.txt"
        if tr.missing:
            mf.write_text("\n".join(sorted(tr.missing)) + "\n", encoding="utf-8")
        elif mf.exists():
            mf.unlink()
        report[c] = len(tr.missing)
    print(f"{changed} file(s) written")
    missing = {k: v for k, v in report.items() if v}
    if missing:
        sys.exit("Missing translations (see i18n/missing-<lang>.txt): " + ", ".join(f"{k} {v}" for k, v in missing.items()))
    print("translations complete:", ", ".join(f"{k} 0 missing" for k in report))
    # Kiswahili fillable PDFs from the English ones (needs pikepdf and reportlab)
    try:
        import pdf_sw
    except ImportError as e:
        sys.exit(f"Kiswahili PDFs not built: {e}. Install with: pip install pikepdf reportlab")
    pdf_sw.main("sw")
    pdf_sw.main("hr")
    # internal wording (Andrew, 31 Dec 2026): none of our own working words on a page or fillable PDF a customer can open
    import subprocess
    if subprocess.run([sys.executable, str(ROOT / "tools/internal_wording_check.py"), str(ROOT)]).returncode:
        sys.exit("Build stopped: internal wording on a page or fillable PDF a customer can open.")


def hand_made():
    return {l.replace(".html", s) for l in LEGACY for s in ("-fr.html", "-ptbr.html")}


if __name__ == "__main__":
    main()
