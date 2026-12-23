# Builds amini-nshimirimana/index.html (29 Nov 2026, Andrew Gatekeeper 1C): customer-facing facts from the 23 Sep 2026 dossier only.
# No photo, no identity or risk lines; the full deck stays private. Run before tools/build.py, which adds the four languages.
import re, html, pathlib
# 21 Dec 2026: rebuilt on the 3 Dec brand, current phone and email.
ROOT = pathlib.Path(__file__).resolve().parent.parent
j = (ROOT / 'jackson-dwanga/index.html').read_text(encoding='utf-8')
page_css = re.search(r'<head>.*?(<style[^>]*>.*?</style>)', j, re.S).group(1)
logo = re.search(r'<div class="brand">\s*<img src="([^"]+)"', j).group(1)
E = html.escape
WA = 'https://wa.me/254723859787?text=' + 'Hello%20Afritech%20Sports%2C%20I%27d%20like%20the%20private%20dossier%20on%20Amini%20Nshimirimana.'
AUD = {
 'clubs': ('MONITOR', "Burundi's U20 captain and the top scorer of the CECAFA U20 group stage, with two double-figure league seasons behind him.",
   'For clubs', ["He scored four goals in his first two group matches at the 2026 CECAFA U20 Championship in Tanzania.",
                 "He captained Burundi U20 in every group match, and Burundi reached the semi-finals.",
                 "He scored 11 league goals in 2024/25 and at least 12 in 2025/26, so the tournament was not a one-week spike."],
   'Ask for the private dossier and the full-match review.'),
 'agents': ('MONITOR', 'A captain and goal scorer whose senior league numbers back up his youth tournament.',
   'For agents', ['His most direct route is African professional football, where his scoring and captaincy carry weight.',
                  'A European U21 or B-team route opens later, once full-match reviews are in.',
                  'We hold a nine-page dossier from 23 September 2026 with the match evidence.'],
   'Ask for the private dossier.'),
 'family': ('READY TO BE SEEN', 'Four goals as captain put Amini on the board. Full-match video is what clubs ask for next.',
   'For Amini and family', ['Your goals and your captaincy are what clubs see first.',
                            'Two strong league seasons show you score at senior level as well.',
                            'We help you put together the full-match video and the documents clubs ask for.'],
   'Talk to us about the plan.'),
 'federation': ('KEEP IN THE PLAN', "Four of Burundi's six group goals, scored as captain, took the U20s to the semi-finals.",
   'For the federation', ["He scored 4 of Burundi's 6 goals in the group stage.",
                          'He led the team as captain in all three group matches.',
                          'He scores in the senior league as well, which supports the senior pathway.'],
   'Ask us for the full dossier.'),
}
tabs = ''.join(f'<label for="aud-{k}" class="tab" role="tab" data-aud="{k}">{t}</label>' for k, t in [('clubs','Clubs'),('agents','Agents'),('family','Player & family'),('federation','Federation')])
radios = ''.join(f'<input type="radio" name="aud" id="aud-{k}" class="aud-r"{" checked" if k=="clubs" else ""}>' for k in AUD)
verd = ''.join(f'<div class="aud-panel" data-aud="{k}"><span class="verdict">{v[0]}</span><p class="pitchline">{E(v[1])}</p></div>' for k, v in AUD.items())
means = ''.join(f'<div class="aud-panel" data-aud="{k}"><h3>{v[2]}</h3><ul class="ticks">' + ''.join(f'<li>{E(x)}</li>' for x in v[3]) + f'</ul><p class="nextstep"><span>Next step</span> {E(v[4])}</p></div>' for k, v in AUD.items())
kpis = [('4', '', 'goals in his first two group matches'), ('67', '%', "of Burundi's group-stage goals"), ('11', '', 'league goals in 2024/25'), ('12+', '', 'league goals in 2025/26'), ('C', '', 'captain of Burundi U20')]
kp = ''.join(f'<div class="kpi" style="--k:{i}"><div class="kv"><span>{a}</span><small>{b}</small></div><p>{E(c)}</p></div>' for i, (a, b, c) in enumerate(kpis))
# newest first (Andrew, 23 Dec 2026)
rows = [('22 September 2026', 'Tanzania 2–0 Burundi', 'No goal against the strongest defence of the group, with a bicycle-kick attempt in the 12th minute.'),
        ('17 September 2026', 'Burundi 2–0 Kenya', 'Two goals: he opened the scoring after ten minutes and added a second-half header. Burundi reached the semi-finals.'),
        ('15 September 2026', 'South Sudan 0–4 Burundi', 'Two goals, before half-time. Captain.')]
tbl = ''.join(f'<tr><td>{E(a)}</td><td><b>{E(b)}</b></td><td>{E(c)}</td></tr>' for a, b, c in rows)
strengths = ['Repeat goal production across the senior league and the CECAFA U20.', 'Attacks central finishing zones with conviction.',
             'Direct in the moments that decide matches.', 'Captaincy and competitive responsibility.',
             'Scores with different actions, including a headed goal against Kenya.', 'Carries his domestic scoring into international youth football.']
fits = ['Transition or vertical attacking teams.', 'Two-forward systems where he attacks depth while a partner connects play.',
        '4-3-3 and 4-2-3-1 systems that send early balls into central finishing zones.']
nexts = ['Link play under pressure.', 'Repeat pressing.', 'Aerial detail.', 'Chances created outside the box.']
markets = [('African professional football', 'High', 'His most direct route: senior scoring and CECAFA impact support a professional striker role.'),
           ('Representation', 'High', 'Clubs and agents have a clear story to work with: captain, top scorer, two scoring seasons.'),
           ('Long-term value', 'Medium to high', 'Grows with full-match reviews and a step up in level.'),
           ('European U21 or B-team', 'Medium', 'A later route, once two or more full matches confirm his movement, link play and pressing.')]
mk = ''.join(f'<li><b>{E(a)}</b> <span class="verdict" style="font-size:13px;padding:3px 8px;text-transform:uppercase">{b}</span><br>{E(c)}</li>' for a, b, c in markets)
li = lambda xs: ''.join(f'<li>{E(x)}</li>' for x in xs)
DESC = "Afritech scouting dashboard: Amini Nshimirimana, Burundi U20 captain and striker at Vision FC."
OG = "Burundi's U20 captain and CECAFA U20 group-stage top scorer, with two double-figure league seasons."
URL = 'https://afritech-advisory.github.io/afritech-sports-cv-desk/amini-nshimirimana/'
out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="robots" content="noai, noimageai"><meta name="copyright" content="© 2026 Afritech Sports Technology and Innovation Group Limited">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Amini Nshimirimana Scouting Dashboard</title>
<meta name="description" content="{E(DESC)}">
<meta property="og:type" content="profile">
<meta property="og:title" content="Amini Nshimirimana | Player CV | Afritech Sports">
<meta property="og:description" content="{E(OG)}">
<meta property="og:url" content="{URL}">
<link rel="canonical" href="{URL}">
{page_css}
<style>.initials{{display:grid;place-items:center;width:150px;height:150px;border-radius:50%;border:5px solid var(--teal);background:#041448;color:#EEF1F7;font:800 48px/1 Montserrat,sans-serif;letter-spacing:.02em}}
.id>div{{min-width:0}}h1{{font-size:clamp(34px,4.1vw,46px)}}
a.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;text-decoration:none}}a.btn.ghost{{background:transparent;color:var(--teal);border:2px solid var(--teal)}}
.nextstep .L{{display:inline;padding:0;margin:0;background:none;font:inherit;letter-spacing:normal;text-transform:none}}.nextstep>span:not(.L) .L{{text-transform:uppercase;letter-spacing:.08em}}
.rec td{{padding:12px 8px;vertical-align:top;border:0}}.rec tr{{border-top:1px solid var(--line)}}.rec td:nth-child(-n+2){{white-space:nowrap}}.rec{{width:100%;border-collapse:collapse}}
@media(max-width:640px){{.initials{{width:120px;height:120px}}.rec tr{{display:block;padding:12px 0}}.rec td{{display:block;padding:2px 0;border:0;white-space:normal!important}}}}
.cols{{display:grid;gap:18px}}@media(min-width:860px){{.cols{{grid-template-columns:1fr 1fr}}}}.cols h3:not(:first-child){{margin-top:22px}}
.mk{{list-style:none;padding:0;margin:0}}.mk li{{margin-bottom:18px}}.afs-langs{{margin:18px 0}}</style>
</head>
<body>
{radios}
<div class="page">
<header class="top"><div class="wrap">
  <div class="brand"><img src="{logo}" alt="Afritech Sports Technology and Innovation Group"><div><b>AMINI NSHIMIRIMANA</b><span>Scouting dashboard · 23 September 2026</span></div></div>
  <nav class="tabs" role="tablist" aria-label="View this page as">{tabs}</nav>
</div></header>
<main class="wrap">
<!-- afs-langs:start --><!-- afs-langs:end -->
<section class="hero sec-hero" id="top">
  <div class="hero-grid">
    <div class="card">
      <div class="id">
        <div class="photo-wrap"><div class="photo"><div class="initials" aria-hidden="true">AN</div><span class="num">9</span></div></div>
        <div><p class="eyebrow">Player CV and scouting dashboard</p><h1>Amini Nshimirimana</h1>
        <p class="sub">Striker · Vision FC · Burundi U20 captain</p></div>
      </div>
      {verd}
      <div class="btns" style="display:flex;flex-wrap:wrap;gap:10px;margin-top:16px"><a class="btn" href="{WA}" target="_blank" rel="noopener">Ask about Amini on WhatsApp</a><a class="btn ghost" href="#record">See his tournament</a></div>
    </div>
    <div class="card means">{means}</div>
  </div>
  <div class="kpis">{kp}</div>
  <ul class="jump" aria-label="Jump to section"><li><a href="#record">Tournament</a></li><li><a href="#game">His game</a></li><li><a href="#fit">Where he fits</a></li><li><a href="#contact">Contact</a></li></ul>
</section>
<section id="record" class="sec"><p class="eyebrow">CECAFA U20 Championship · Tanzania 2026</p><h2>Four goals in his first two matches</h2>
<p class="lead">Burundi scored six goals in the group stage. Amini scored four of them and captained the team in every match.</p>
<table class="rec"><tbody>{tbl}</tbody></table></section>
<section id="game" class="sec"><p class="eyebrow">His game</p><h2>A vertical striker who arrives early in the box</h2>
<p class="lead">He attacks the space behind or between the centre-backs, arrives early in central finishing zones and finishes quickly.</p>
<div class="cols"><div class="card"><h3>Current strengths</h3><ul class="ticks">{li(strengths)}</ul></div>
<div class="card"><h3>Teams he suits</h3><ul class="ticks">{li(fits)}</ul><h3>Next to build</h3><ul class="ticks">{li(nexts)}</ul></div></div></section>
<section id="fit" class="sec"><p class="eyebrow">Where he fits</p><h2>African professional football first</h2>
<div class="card"><ul class="mk">{mk}</ul></div></section>
<section id="contact" class="sec"><p class="eyebrow">Contact</p><h2>Ask for the private dossier</h2>
<p class="lead">Our nine-page dossier of 23 September 2026 holds the match evidence, his role profile and the next steps. It is shared privately with clubs, agents and the federation.</p>
<div class="btns" style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="{WA}" target="_blank" rel="noopener">Ask about Amini on WhatsApp</a><a class="btn ghost" href="mailto:andrewrukidi@gmail.com?subject=Amini%20Nshimirimana%20dossier">Email andrewrukidi@gmail.com</a></div>
<p class="how" style="margin-top:18px">Built from published match reports and league records. Produced by Afritech Sports Technology and Innovation Group Limited.</p></section>
</main></div>
</body></html>
'''
(ROOT / 'amini-nshimirimana').mkdir(exist_ok=True)
(ROOT / 'amini-nshimirimana/index.html').write_text(out, encoding='utf-8')
print(len(out))
