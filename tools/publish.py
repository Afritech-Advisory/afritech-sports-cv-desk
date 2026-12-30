"""Write the two folders the CV Desk is published from (Andrew, 30 Dec 2026: the desks run from the main website).

    python3 tools/publish.py site DIR     the live desk: copy DIR onto cv-desk/ on the `main` branch of
                                          AfritechSports/afritechsports.github.io
    python3 tools/publish.py old DIR      the old address: copy DIR onto the `main` branch of this repository

Run tools/build.py first. The old address stays up for good, because its links are in posts, emails and PDFs:
- every page forwards to the same page at the new address, in the same language and at the same section, and keeps
  its title, description and share picture so an old link still shows its preview;
- pictures, films and PDFs stay where they are;
- forms and form dashboards keep a person's half-finished answers in that person's own browser, under the old address.
  They forward only when nothing is saved there. Anyone with saved answers keeps the working page.
"""
import html as H
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from seo import SITE

PRIVATE = (".claude/", ".github/", "tools/", "i18n/", "data/")
KEEP_META = re.compile(r'<meta[^>]*(?:property="og:|name="(?:twitter:|description|robots))[^>]*>')


def files():
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, check=True)
    for f in sorted(set(out.stdout.decode().split("\0")) - {""}):
        if not f.startswith(PRIVATE) and not f.endswith(".md") and f != ".gitignore" and (ROOT / f).exists():
            yield f


def new_url(f):
    return SITE + (f[: -len("index.html")] if f.endswith("index.html") else f)


def go(url):
    return f'location.replace("{url}"+location.search+location.hash)'


def stub(f, h):
    u = new_url(f)
    head = h[: h.index("</head>")]
    title = re.search(r"<title>(.*?)</title>", head, re.S)
    lang = re.search(r'<html[^>]*lang="([^"]+)"', h)
    t = title.group(1).strip() if title else "Afritech Sports CV Desk"
    return (f'<!doctype html><html lang="{lang.group(1) if lang else "en"}"><head><meta charset="utf-8"><title>{t}</title>'
            f'<script>{go(u)}</script><noscript><meta http-equiv="refresh" content="0; url={u}"></noscript>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="canonical" href="{u}">'
            + "".join(KEEP_META.findall(head)) + f'</head><body><p><a href="{u}">{t}</a></p></body></html>\n')


def keeper(f, h):
    """A form or dashboard: forward unless this browser holds saved answers for it."""
    if "afritech_draft_" in h:
        has = "!!localStorage.getItem('afritech_draft_'+(location.pathname.split('/').pop()||'form').replace(/\\.html$/,''))"
    else:
        has = "Object.keys(localStorage).some(function(k){return /^afritech-dash-/.test(k)&&k!=='afritech-dash-lang'})"
    js = f"<script>(function(){{var d=false;try{{d={has}}}catch(e){{}}if(!d){go(new_url(f))}}})()</script>"
    return re.sub(r"<head[^>]*>", lambda m: m.group(0) + js, h, count=1)


def main(kind, dest):
    dest = pathlib.Path(dest).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    n = {"pages": 0, "forms": 0, "files": 0}
    for f in files():
        google = f.startswith("google")
        if kind == "site" and google:
            continue  # the home site has its own
        d = dest / f
        d.parent.mkdir(parents=True, exist_ok=True)
        if kind == "old" and f == "sitemap.xml":
            continue  # search engines read the list at the new address
        if kind == "old" and f.endswith(".html") and not google:
            h = (ROOT / f).read_text(encoding="utf-8")
            saved = "localStorage.getItem(KEY)" in h
            d.write_text(keeper(f, h) if saved else stub(f, h), encoding="utf-8")
            n["forms" if saved else "pages"] += 1
        else:
            shutil.copyfile(ROOT / f, d)
            n["files"] += 1
    print(kind, n)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("site", "old"):
        sys.exit(__doc__)
    main(*sys.argv[1:])
