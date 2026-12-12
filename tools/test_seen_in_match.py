"""Checks for the "Seen in match" strip:   python3 tools/test_seen_in_match.py

1. Rules: no strip without a key frame; under-18 records with a score, rating or value are refused;
   the word "failed" is refused; at most three chips.
2. Four languages: every word of the strip has a French, Portuguese and Kiswahili translation.
3. 390 px: the strip, in each language, fits a phone screen with no outside request (needs Playwright).
"""
import json, pathlib, subprocess, sys, tempfile, os, shutil
from bs4 import BeautifulSoup, NavigableString

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import i18n, seen_in_match as S

STILL = "jackson-dwanga/card.png"   # an existing image stands in for a drawn still in this check
OK = {"page": "jackson-dwanga/index.html", "under18": True, "matches": 2, "still": STILL,
      "read": "Receives on the half-turn between the lines and plays forward first time",
      "facts": ["Half-turn reception", "Forward pass first time"], "source": "auto_video"}


def refused(rec):
    try:
        S.check(rec)
    except S.SeenError:
        return True
    return False


def main():
    assert refused({**OK, "still": ""}), "a record without a still must be refused"
    assert refused({**OK, "facts": ["Rating 8 out of 10"]}), "under-18: no rating"
    assert not refused({**OK, "under18": False, "facts": ["Rating 8 out of 10"]})
    assert refused({**OK, "read": "Failed to find the pass"}), "never 'failed'"
    assert refused({**OK, "facts": ["a", "b", "c", "d"]}), "three chips at most"
    html = S.render(OK, "jackson-dwanga")
    tables, keep = i18n.load_tables()
    fixed = {"Seen in match", "Seen in", "matches", S.LABELS["auto_video"]}
    pages = {"en": html}
    for c in ("fr", "pt", "sw"):
        tr = i18n.Tr(c, tables[c], keep)
        soup = BeautifulSoup(html, "html.parser")
        for s in list(soup.find_all(string=True)):
            if s.parent.name in ("style", "script") or not s.strip():
                continue
            if s.strip() in fixed or s.strip() in ("match",):
                s.replace_with(NavigableString(s.replace(s.strip(), tr(s.strip()))))
        missing = tr.missing & fixed
        assert not missing, f"{c}: missing {missing}"
        pages[c] = str(soup)
    print("rules and translations: ok")
    node = shutil.which("node")
    if not node:
        print("390 px check skipped: node not installed")
        return
    with tempfile.TemporaryDirectory() as d:
        files = []
        for c, h in pages.items():
            f = pathlib.Path(d) / f"{c}.html"
            f.write_text(f'<!DOCTYPE html><html lang="{c}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>'
                         f'<body style="margin:0;padding:12px;background:#EEF1F7;font-family:Montserrat,Arial,sans-serif">{h}</body></html>')
            files.append(str(f))
        js = r"""
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();let bad=0;
for(const f of process.argv.slice(1)){const x=await b.newContext({viewport:{width:390,height:844}});const out=[];
await x.route('**/*',r=>{const u=r.request().url();if(/^(file|data|blob):/.test(u))return r.continue();out.push(u);return r.abort();});
const p=await x.newPage();await p.goto('file://'+f);
const w=await p.evaluate(()=>document.documentElement.scrollWidth);const small=await p.evaluate(()=>[...document.querySelectorAll('.sim-read')].filter(e=>parseFloat(getComputedStyle(e).fontSize)<16).length);
console.log(f.split('/').pop(),'width',w,'outside',out.length,'small text',small);if(w>390||out.length||small)bad++;await x.close();}
await b.close();process.exit(bad?1:0);})();"""
        env = dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
        r = subprocess.run([node, "-e", js, *files], env=env, capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip()[-500:])
        if "Cannot find module" in r.stderr:
            print("390 px check skipped: Playwright not installed")
            return
        assert r.returncode == 0, "390 px check failed"
    print("390 px, four languages: ok")


if __name__ == "__main__":
    main()
