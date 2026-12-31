"""Newest first, everywhere (Andrew, 23 and 30 Dec 2026), on every CV Desk page and in every language.

Stops when a row of match pictures, a readings table with one match per column, or a list or table body whose
items all carry a full date has an older item above a newer one. Numbered source lists keep their set order.
Run: python3 tools/test_newest_first.py
"""
import pathlib, re, sys
from bs4 import BeautifulSoup, SoupStrainer

ROOT = pathlib.Path(__file__).resolve().parent.parent
NUM = re.compile(r"\b(\d{1,2})\.\s?(\d{1,2})\.\s?(20\d\d)\b")
MONTHS = "January February March April May June July August September October November December".split()
WORD = re.compile(r"\b(\d{1,2}) (" + "|".join(MONTHS) + r") (20\d\d)\b")


def day(e):
    t = e.get_text(" ", strip=True)
    hits = [(m.start(), (int(m[3]), int(m[2]), int(m[1]))) for m in NUM.finditer(t)]
    hits += [(m.start(), (int(m[3]), MONTHS.index(m[2]) + 1, int(m[1]))) for m in WORD.finditer(t)]
    return min(hits)[1] if hits else None


def lists(soup):
    for e in soup.select(".shots"):
        yield "match pictures", e.find_all("figure", recursive=False)
    for e in soup.select("thead tr"):
        yield "readings table", e.find_all("th", recursive=False)[1:]
    for e in soup.find_all(["ul", "tbody"]):
        if not any("src" in c or "source" in c for c in e.get("class") or []):
            yield "list", e.find_all(["li", "tr"], recursive=False)


bad, seen = [], 0
for f in sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT)
    if rel.parts[0] in ("tools", "node_modules", "i18n"):
        continue
    for name, items in lists(BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser", parse_only=SoupStrainer(["ul", "table", "div"]))):
        days = [day(i) for i in items]
        if len(days) < 2 or None in days:
            continue
        seen += 1
        if days != sorted(days, reverse=True):
            bad.append(f"{rel}: {name} is not newest first: {days}")
print("\n".join(sorted(set(bad))) or f"newest-first check passed: {seen} dated lists")
if not seen:
    sys.exit("No dated list found: the check is not reading the pages.")
sys.exit(1 if bad else 0)
