""""Seen in match" evidence strip on player pages (Afritech Sports key-moment layer, 12 Dec 2026).

One drawn still from a match the player played, up to three fact chips, "Seen in N matches" and the
source label. It appears only when a key frame exists for that player: no frame, no strip, and no
number is ever shown as zero for lack of video.

Data: data/seen-in-match.json, a list of records written by the automatic pipeline of the pinned
afritech_matchdata package (nothing is placed or tagged by hand):

    {"page": "jackson-dwanga/index.html", "under18": true, "matches": 2,
     "still": "jackson-dwanga/seen-in-match.jpg", "read": "...", "facts": ["...", "..."],
     "source": "auto_video" | "360" | "tracking", "match": "Team A v Team B, 7 Nov 2026"}

Under-18 players: no score or rating of any kind, only what was seen, and never the word "failed".
The strip's words are page text, so the four-language build translates them where the page is translated.

    python3 tools/seen_in_match.py --check    # validate the data file without writing pages
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "seen-in-match.json"
START, END = "<!-- seen-in-match:start -->", "<!-- seen-in-match:end -->"
LABELS = {
    "auto_video": "Estimated automatically from match video by Afritech Sports",
    "360": "Positions measured from open match data, drawn by Afritech Sports",
    "tracking": "Positions measured from tracking data, drawn by Afritech Sports",
}
SCORE_WORDS = re.compile(r"\b(score|scored \d|rating|rated|grade|/10|out of 10|valuation|value)\b", re.I)


class SeenError(ValueError):
    pass


def check(rec):
    for k in ("page", "still", "read", "source"):
        if not rec.get(k):
            raise SeenError(f"{rec.get('page', '?')}: '{k}' is missing; the strip is only shown with a key frame")
    if rec["source"] not in LABELS:
        raise SeenError(f"{rec['page']}: unknown source {rec['source']!r}")
    if not (ROOT / rec["still"]).exists():
        raise SeenError(f"{rec['page']}: still {rec['still']} not found")
    words = " ".join([rec["read"], *rec.get("facts", [])])
    if re.search(r"\bfail", words, re.I):
        raise SeenError(f"{rec['page']}: client-safe wording, never 'failed'")
    if rec.get("under18") and SCORE_WORDS.search(words):
        raise SeenError(f"{rec['page']}: under-18 player, only what was seen: no score, rating or value")
    if len(rec.get("facts", [])) > 3:
        raise SeenError(f"{rec['page']}: at most three fact chips")
    return rec


def render(rec, page_dir):
    rec = check(rec)
    still = pathlib.PurePosixPath(rec["still"]).relative_to(page_dir) if rec["still"].startswith(page_dir + "/") else "../" + rec["still"]
    chips = "".join(f'<span class="sim-chip">{H.escape(f)}</span>' for f in rec.get("facts", [])[:3])
    n = int(rec.get("matches") or 1)
    seen = (f'<p class="sim-n">Seen in <b>{n}</b> match</p>' if n == 1 else f'<p class="sim-n">Seen in <b>{n}</b> matches</p>')
    return (f'{START}<section id="seen-in-match" class="sec sim"><h2>Seen in match</h2>'
            f'<div class="sim-grid"><img alt="" loading="lazy" src="{H.escape(str(still))}">'
            f'<div><p class="sim-read">{H.escape(rec["read"])}</p><div class="sim-chips">{chips}</div>{seen}'
            f'<p class="sim-src">{LABELS[rec["source"]]}</p></div></div></section>'
            f'<style>{CSS}</style>{END}')


CSS = (".sim{background:#E4EAF3;border-radius:16px;padding:20px;margin:20px 0}"
       ".sim h2{margin:0 0 12px;color:#041448}"
       ".sim-grid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:18px;align-items:start}"
       ".sim-grid img{width:100%;border-radius:12px;display:block;aspect-ratio:16/9;object-fit:cover;background:#EEF1F7}"
       ".sim-read{font-size:17px;line-height:1.65;margin:0 0 10px;color:#041448}"
       ".sim-chips{display:flex;flex-wrap:wrap;gap:6px}"
       ".sim-chip{background:#E6F0FA;color:#0059AD;font-size:13px;font-weight:800;border-radius:8px;padding:6px 9px}"
       ".sim-n{font-size:16px;margin:10px 0 0;color:#041448}.sim-src{font-size:13px;color:#4A5A7A;margin:8px 0 0}"
       "@media(max-width:700px){.sim-grid{grid-template-columns:1fr}}")


def apply(before='<section id="story"'):
    """Insert or refresh the strip on every page named in the data file. Returns pages changed."""
    recs = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else []
    changed = []
    for rec in recs:
        p = ROOT / rec["page"]
        html = p.read_text(encoding="utf-8")
        html = re.sub(re.escape(START) + ".*?" + re.escape(END), "", html, flags=re.S)
        block = render(rec, str(pathlib.PurePosixPath(rec["page"]).parent))
        i = html.find(before)
        i = i if i >= 0 else html.rfind("</main>")
        new = html[:i] + block + html[i:]
        if new != p.read_text(encoding="utf-8"):
            p.write_text(new, encoding="utf-8")
            changed.append(rec["page"])
    return changed


if __name__ == "__main__":
    recs = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else []
    for r in recs:
        check(r)
    if "--check" in sys.argv:
        print(f"{len(recs)} record(s) valid")
    else:
        print("changed:", apply())
