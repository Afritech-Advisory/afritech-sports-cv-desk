"""One address per language, so Google shows Croatian searchers the Croatian page (Andrew, 21 Dec 2026:
"Everything should be in Croatian just like in the English version and google search as in Croatian").
Same method as the home site (redesign/seo_langs.py there).

- Desk pages and profiles keep their English address and still switch language in place. Each also gets fr.html,
  sw.html, pt.html and hr.html in its folder: that language only, with its own title, description and canonical.
- Forms already have one file per language; they get a description, a canonical address and links to each other.
- sitemap.xml lists every address with its other languages. Sample layouts (not real people) stay out of Google.

Titles and descriptions of the desk pages: i18n/seo.json. The build stops if one is missing."""
import html as H
import json, pathlib, posixpath, re
from bs4 import BeautifulSoup
import i18n

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://afritechsports.github.io/cv-desk/"
HL = {"en": "en", "fr": "fr", "pt": "pt-BR", "sw": "sw", "hr": "hr"}
OG = {"en": "en_GB", "fr": "fr_FR", "pt": "pt_BR", "sw": "sw_KE", "hr": "hr_HR"}
NAMES = {c: lab for c, lab, _, _ in i18n.LANGS_IP}
SUF = {"en": "", **{c: s for c, _, _, s in i18n.OTHER + i18n.IP_EXTRA}}
LANG_WORD = {"en": "Language", "fr": "Langue", "pt": "Idioma", "sw": "Lugha", "hr": "Jezik"}
E = lambda s: H.escape(s, quote=True)


def folder(page):
    return page[: -len("index.html")]


def page_url(page, c):
    return SITE + folder(page) + ("" if c == "en" else c + ".html")


def form_url(src, c):
    return SITE + src.replace(".html", SUF[c] + ".html")


def alternates(urls):
    return "".join(f'<link rel="alternate" hreflang="{HL[c]}" href="{u}"/>' for c, u in urls.items()) + \
        f'<link rel="alternate" hreflang="x-default" href="{urls["en"]}"/>'


def clean(h):
    return re.sub(r"<!-- afs-seo:start -->.*?<!-- afs-seo:end -->", "", h, flags=re.S)


def block(inner):
    return "<!-- afs-seo:start -->" + inner + "<!-- afs-seo:end -->"


def add_head(h, inner):
    i = h.find("</head>")
    return h[:i] + block(inner) + h[i:]


def drop_meta(h, *names):
    """Remove tags the language copy writes itself (attribute order differs from page to page)."""
    head, rest = h[: h.find("</head>")], h[h.find("</head>"):]
    for n in names:
        head = re.sub(rf'<meta(?=[^>]*(?:name|property)="{re.escape(n)}")[^>]*>\n?', "", head)
    head = re.sub(r'<link(?=[^>]*rel="canonical")[^>]*>\n?', "", head)
    return head + rest


def copy_html(en_html, page, c, codes, meta, inplace, trs):
    """The page in one language only, readable without any script."""
    h = re.sub(r'<script id="afs-i18n-js">.*?</script>', "", clean(en_html), flags=re.S)
    h = re.sub(r"<!-- afs-radios:start -->.*?<!-- afs-radios:end -->", "", h, flags=re.S)
    # script messages of the page (window.__afsD) in this language
    m = re.search(r"window\.__afsD=(\{.*?\});\(function", en_html, flags=re.S)
    msgs = json.loads(m.group(1)).get(c, {}) if m else {}
    h = h.replace('<script>window.__afsT=function', f'<script>window.__afsLang="{c}";window.__afsD=' +
                  json.dumps({c: msgs}, ensure_ascii=False).replace("</", "<\\/") + ';try{localStorage.setItem("afs-lang","' + c + '")}catch(e){}window.__afsT=function', 1)
    soup = BeautifulSoup(h, "html.parser")
    for sp in soup.select("span.L[data-l]"):
        if sp.get("data-l") == c:
            sp.unwrap()
        else:
            sp.decompose()
    st = soup.find("style", id="afs-i18n-css")
    if st:
        st.string = re.sub(r"\.lr\{[^}]*\}|#l-[^{]*\{[^}]*\}", "", st.string).replace(".afs-langs label", ".afs-langs a") + \
            ".afs-langs a{text-decoration:none}.afs-langs a.on{background:#0059AD;color:#fff;border-color:#0059AD}.afs-langs a:focus-visible{outline:2px solid #0059AD;outline-offset:3px}"
    for nav in soup.select("nav.afs-langs"):
        nav.clear()
        nav["aria-label"] = LANG_WORD[c]
        for k in codes:
            a = soup.new_tag("a", href="./?lang=en" if k == "en" else k + ".html", lang=HL[k], hreflang=HL[k])
            a.string = NAMES[k]
            if k == c:
                a["class"], a["aria-current"] = "on", "page"
            nav.append(a)
    here = posixpath.dirname(page)
    for a in soup.find_all("a", href=True):
        if a.find_parent("nav", class_="afs-langs"):
            continue
        if a.get(f"data-href-{c}"):
            a["href"] = a[f"data-href-{c}"]
        elif a["href"].startswith(i18n.HOME) and not a["href"].startswith(i18n.DESK_SITES):
            a["href"] = i18n.add_param(a["href"], "lang", c)
        elif not re.match(r"^(https?:|mailto:|tel:|#|data:|javascript:)", a["href"]):
            p, hs, frag = a["href"].partition("#")
            p, qs, q = p.partition("?")
            t = posixpath.normpath(posixpath.join(here, p or "."))
            t = "index.html" if t == "." else t if t.endswith(".html") else t + "/index.html"
            if t in inplace and c in inplace[t]:
                a["href"] = (posixpath.relpath(posixpath.join(posixpath.dirname(t), c + ".html"), here or ".")) + (hs + frag)
            elif p.endswith("-dashboard.html"):
                a["href"] = p + "?lang=" + c + hs + frag
        for k in list(a.attrs):
            if k.startswith("data-href-"):
                del a[k]
    for t in soup.find_all(attrs={"aria-label": True}):
        k = i18n.norm(t["aria-label"])
        if k in trs[c].d:
            t["aria-label"] = trs[c].d[k]
    for im in soup.find_all("img", alt=True):
        k = i18n.norm(im["alt"])
        if k in trs[c].d:
            im["alt"] = trs[c].d[k]
    h = str(soup)
    t, d = meta
    h = re.sub(r"<html lang=\"[^\"]*\"", f'<html lang="{HL[c]}"', h, count=1)
    h = re.sub(r"<title>.*?</title>", lambda _: f"<title>{E(t)}</title>", h, count=1, flags=re.S)
    h = drop_meta(h, "description", "og:title", "og:description", "og:url", "og:locale")
    return add_head(h, f'<meta name="description" content="{E(d)}"/><meta property="og:title" content="{E(t)}"/>'
                       f'<meta property="og:description" content="{E(d)}"/><meta property="og:url" content="{page_url(page, c)}"/>'
                       f'<meta property="og:locale" content="{OG[c]}"/><link rel="canonical" href="{page_url(page, c)}"/>'
                       + alternates({k: page_url(page, k) for k in codes}))


def profile_row(page, c):
    """English / Hrvatski row under the site bar of a player profile."""
    row = i18n.lang_row("x", c)
    links = "".join(f'<a href="{h}" hreflang="{k}" lang="{k}"{" class=on aria-current=true" if k == c else ""}>{NAMES[k]}</a>'
                    for k, h in (("en", i18n.profile_href(page, page, False)), ("hr", i18n.PROFILES[page])))
    return re.sub(r"(<nav [^>]*>).*?(</nav>)", lambda m: m.group(1) + links + m.group(2), row, count=1, flags=re.S)


ENGLISH = re.compile(r"\b(the|and|with|for|from|after|on|in|to|of|at|as|why|who)\b", re.I)
# the evidence panel looks its texts up by their English name, so Croatian is put in as it is shown
SHOWN = [("esc(name)", "esc(HRT(name))"), ("esc(d.c)", "esc(HRT(d.c))"), ("esc(d.dom)", "esc(HRT(d.dom))"), ("esc(d.e)", "esc(HRT(d.e))"),
         ("(d.g||'Next review')", "(d.g||HRT('Next review'))")]


# words that mean something else on one page: a winning goal, a spoken language
HERE = {"seb-fisher/index.html": {"Winner": "Pobj. gol"}, "scouts/alen-suljic/index.html": {"English": "Engleski"}}


def profile_copy(en_html, page, tr, inplace):
    """The Croatian copy of an English-only profile. Titles of newspaper sources stay as published."""
    own = page.startswith("scouts/")  # Alen's page holds English and French side by side; the Croatian copy is made from the English
    if own:
        en_html = re.sub(r'<script id="afs-i18n-js">.*?</script>', "", en_html, flags=re.S)
        msgs = {w: tr(w) for w in ("Copy email", "Copied", "Selected: copy it")}
        a, b = "<script>window.__afsT=function", "document.documentElement.lang=k;document.title=titles[k];"
        assert en_html.count(a) == 1 and en_html.count(b) == 1
        en_html = en_html.replace(a, '<script>window.__afsLang="hr";window.__afsD=' + json.dumps({"hr": msgs}, ensure_ascii=False) + ";window.__afsT=function").replace(b, "")
    soup = BeautifulSoup(en_html, "html.parser")
    if own:
        for el in soup.select(".pg-fr, #l-fr, span.L[data-l=fr]"):
            el.decompose()
        for el in soup.select("span.L[data-l=en]"):
            el.unwrap()
        for el in soup.select(".pg-en"):
            el["lang"] = "hr"
            del el["data-i18n"]
        for nav in soup.select("nav.cv-langs"):
            nav.clear()
            for c, u in (("en", "./?lang=en"), ("fr", "./?lang=fr"), ("hr", "hr.html")):
                a = soup.new_tag("a", href=u, lang=c, hreflang=c)
                a.string = NAMES[c]
                if c == "hr":
                    a["class"], a["aria-current"] = "on", "page"
                nav.append(a)
        soup = BeautifulSoup(str(soup), "html.parser")  # join the texts left split by the unwrapping
    for s in list(i18n.texts(soup)):
        if s.find_parent("nav", class_="cv-langs"):
            continue
        k = i18n.norm(s)
        lead, trail = s[: len(s) - len(s.lstrip())], s[len(s.rstrip()):]
        v = HERE.get(page, {}).get(k) or tr(k)
        if v == k and ENGLISH.search(k) and s.parent.name not in ("title",):
            s.parent["translate"], s.parent["lang"] = "no", "en"  # an English source title, marked as such
        s.replace_with(lead + v + trail)
    for el in soup.find_all(True):
        for a in ("alt", "title", "aria-label", "placeholder"):
            if el.has_attr(a) and i18n.needs(el[a]):
                el[a] = tr(i18n.norm(el[a]))
    here = posixpath.dirname(page)
    for a in soup.find_all("a", href=True):
        if a.find_parent("nav", class_="cv-langs"):
            continue
        for k in [k for k in a.attrs if k.startswith("data-href-")]:
            del a[k]
        h = a["href"]
        t = i18n.profile_target(page, h)
        if t:
            a["href"] = i18n.profile_href(page, t, True) + ("#" + h.split("#")[1] if "#" in h else "")
        elif h == SITE:  # before HOME: the desk now sits inside the home site's address
            a["href"] = SITE + "hr.html"
        elif h.startswith(i18n.HOME) and not h.startswith(i18n.DESK_SITES):
            a["href"] = i18n.add_param(h, "lang", "hr")
        elif h in i18n.LANG_FOLDERS:
            a["href"] = h + "hr/"
        elif not re.match(r"^(https?:|mailto:|tel:|#|data:|javascript:)", h):
            p = re.split(r"[?#]", h)[0]
            q = posixpath.normpath(posixpath.join(here, p))
            q = "index.html" if q == "." else q if q.endswith(".html") else q + "/index.html"
            if q in inplace and "hr" in inplace[q]:
                a["href"] = posixpath.relpath(posixpath.join(posixpath.dirname(q), "hr.html"), here)
    for sc in soup.find_all("script"):
        t = sc.string
        if not t or "afs-bar" in t:
            continue
        if "var EV = " in t:
            ev = json.JSONDecoder().raw_decode(t[t.index("var EV = ") + 9:])[0]
            words = set(ev) | {str(v[k]) for v in ev.values() for k in ("dom", "c", "e")} | {"Next review"}
            t = "var HRT=(function(m){return function(s){return m[s]||s}})(" + json.dumps({w: tr(w) for w in sorted(words)}, ensure_ascii=False) + ");" + t
            for a, b in SHOWN:
                assert t.count(a) == 1, a
                t = t.replace(a, b)
        for w in ("Tap to replay", "Copied", "Copy email", "Selected: copy it", "Selected. Press copy on your keyboard."):
            t = t.replace(f"'{w}'", f"'{tr(w)}'")
        sc.string = t
    out = str(soup)
    return re.sub(r'<html(?: lang="[^"]*")?', '<html lang="hr"', out, count=1)


def profiles(build, seo, copies):
    out, rows = 0, []
    tr = build.TRS["hr"]
    for page, name in i18n.PROFILES.items():
        h = clean((ROOT / page).read_text(encoding="utf-8"))
        h = re.sub(r"<!-- afs-lang:start -->.*?<!-- afs-lang:end -->", "", h, flags=re.S)
        own = page.startswith("scouts/")
        if own:
            h = re.sub(r'<link(?=[^>]*rel="alternate")(?=[^>]*hreflang)[^>]*>', "", h)
            h = re.sub(r'<a class="to-hr".*?</a>|<style id="cv-langs-a">.*?</style>', "", h)
            h = re.sub(r'(<nav [^>]*class="langs cv-langs"[^>]*>.*?)(</nav>)', r'\1<a class="to-hr" href="hr.html" hreflang="hr" lang="hr">Hrvatski</a>\2', h, flags=re.S)
            css = re.search(r"\.(?:cv-)?langs label\{([^}]*)\}", h).group(1)
            h = h.replace("</head>", "<style id=\"cv-langs-a\">.cv-langs a{" + css + ";text-decoration:none}.cv-langs a.on{background:var(--teal,#0059AD);border-color:var(--teal,#0059AD)}</style></head>", 1)
        urls = {"en": SITE + (folder(page) if page.endswith("index.html") else page), "hr": SITE + posixpath.dirname(page) + "/" + name}
        for c, f in (("en", page), ("hr", posixpath.dirname(page) + "/" + name)):
            v = h if c == "en" else profile_copy(h, page, tr, copies)
            if not own:
                i = v.index("<!-- afs-bar:end -->") + len("<!-- afs-bar:end -->")
                v = v[:i] + profile_row(page, c) + v[i:]
            t, d = seo[page][c]
            v = re.sub(r"<title>.*?</title>", lambda _: f"<title>{E(t)}</title>", v, count=1, flags=re.S)
            v = drop_meta(v, "description", "og:title", "og:description", "og:url", "og:locale")
            v = add_head(v, f'<meta name="description" content="{E(d)}"/><meta property="og:title" content="{E(t)}"/>'
                         f'<meta property="og:description" content="{E(d)}"/><meta property="og:url" content="{urls[c]}"/>'
                         f'<meta property="og:locale" content="{OG[c]}"/><link rel="canonical" href="{urls[c]}"/>' + alternates(urls))
            out += build.write(f, v)
        rows.append(urls)
    return out, rows


def form_text(h):
    """Title and one-line description of a form, from its own heading and introduction."""
    soup = BeautifulSoup(h[h.find("<body"):], "html.parser")
    h1 = i18n.norm(soup.find("h1").get_text(" "))
    head = soup.find("h1").find_parent("header") or soup.find("h1").parent
    ps = [i18n.norm(p.get_text(" ")) for p in head.find_all("p")]
    d = max((p for p in ps if not re.search(r"\d\s?%", p)), key=len, default=h1)
    d = d.split(" — ")[0].rstrip(".") + "."
    if len(d) > 158:
        d = d[:157].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return h1, d


def main(build):
    """Runs last. build is tools/build.py's module; returns the language copies written."""
    seo = json.loads((i18n.I18N / "seo.json").read_text(encoding="utf-8"))
    trs, out, rows, missing = build.TRS, 0, [], []
    noindex = [p for p in build.INPLACE if "sample-layout" in p]
    pages = {p: codes for p, codes in build.INPLACE.items() if p not in noindex and p not in build.OWN_LANGS}
    for page, codes in pages.items():
        for c in codes:
            if c not in seo.get(page, {}):
                missing.append(f"{page} {c}")
    if missing:
        raise SystemExit("Missing title and description in i18n/seo.json: " + ", ".join(missing))
    copies = {**build.INPLACE}
    for p in build.OWN_LANGS:
        copies.pop(p, None)
    for page, codes in copies.items():
        p = ROOT / page
        h = clean(p.read_text(encoding="utf-8"))
        idx = page in pages
        if idx:
            t, d = seo[page]["en"]
            en = re.sub(r"<title>.*?</title>", lambda _: f"<title>{E(t)}</title>", h, count=1, flags=re.S)
            en = drop_meta(en, "description")
            en = add_head(en, f'<meta name="description" content="{E(d)}"/><link rel="canonical" href="{page_url(page, "en")}"/>'
                          + alternates({k: page_url(page, k) for k in codes}))
            # the in-place switch shows each language's own title in the browser tab
            en = re.sub(r"(var L=\[[^\]]*\],T=)\{.*?\}(,H=)", lambda m: m.group(1) + json.dumps({k: seo[page][k][0] for k in codes}, ensure_ascii=False) + m.group(2), en, count=1, flags=re.S)
        else:
            en = h
        out += build.write(page, en)
        for c in codes:
            if c == "en":
                continue
            if idx:
                meta = seo[page][c]
            else:
                soup = BeautifulSoup(h[: h.find("</head>")], "html.parser")
                t = trs[c](i18n.norm(soup.title.string))
                meta = (t, t)
            v = copy_html(h, page, c, codes, meta, copies, trs)
            out += build.write(folder(page) + c + ".html", v)
        if idx:
            rows.append({c: page_url(page, c) for c in codes})
    for src in build.GENERATED + build.LEGACY:
        codes = ["en", "fr", "pt", "sw"] + (["hr"] if src in i18n.HR_FORMS else [])
        urls = {c: form_url(src, c) for c in codes}
        for c in codes:
            f = src.replace(".html", SUF[c] + ".html")
            h = clean((ROOT / f).read_text(encoding="utf-8"))
            t, d = form_text(h)
            h = drop_meta(h, "description", "og:title", "og:description", "og:url", "og:locale")
            out += build.write(f, add_head(h, f'<meta name="description" content="{E(d)}"/><meta property="og:title" content="{E(t)} | Afritech Sports"/>'
                               f'<meta property="og:description" content="{E(d)}"/><meta property="og:url" content="{urls[c]}"/>'
                               f'<meta property="og:locale" content="{OG[c]}"/><link rel="canonical" href="{urls[c]}"/>' + alternates(urls)))
        rows.append(urls)
    n, more = profiles(build, seo, copies)
    out, rows = out + n, rows + more
    xs = []
    for urls in rows:
        alt = "".join(f'<xhtml:link rel="alternate" hreflang="{HL[c]}" href="{u}"/>' for c, u in urls.items()) + \
            f'<xhtml:link rel="alternate" hreflang="x-default" href="{urls["en"]}"/>'
        xs += [f"<url><loc>{u}</loc>{alt}</url>" for u in urls.values()]
    for p in build.SINGLE:
        xs.append(f"<url><loc>{SITE}{p}</loc></url>")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(xs) + "\n</urlset>\n"
    if not (ROOT / "sitemap.xml").exists() or (ROOT / "sitemap.xml").read_text(encoding="utf-8") != sm:
        (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
        out += 1
    print(f"search addresses: {len(xs)} in sitemap.xml")
    return out


def copy_files(build):
    """Language copies this module writes; the rest of the build leaves them alone."""
    return {folder(p) + c + ".html" for p, codes in build.INPLACE.items() if p not in build.OWN_LANGS for c in codes if c != "en"} | \
        {posixpath.dirname(p) + "/" + n for p, n in i18n.PROFILES.items()}
