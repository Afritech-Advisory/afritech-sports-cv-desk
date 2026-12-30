# Afritech Sports CV Desk

Football CVs for players, coaches, scouts and analysts, built and reviewed by Afritech Sports Technology and Innovation Group Limited.

Live: https://afritechsports.github.io/cv-desk/

© 2026 Afritech Sports Technology and Innovation Group Limited. All rights reserved. The forms, questions, layouts and pages in this repository may not be copied, adapted, republished or used to train AI systems without written permission. Contact: andrewrukidi@gmail.com

## Where it lives (Andrew, 30 Dec 2026: the desks run from the main website)

- **Work here, on the `source` branch.** Pull requests go to `source`.
- **Live desk:** the `cv-desk/` folder on the `main` branch of AfritechSports/afritechsports.github.io. After a change: `python3 tools/build.py`, then `python3 tools/publish.py site DIR`, copy DIR onto that folder and open a pull request there.
- **Old address** (afritech-advisory.github.io/afritech-sports-cv-desk/): the `main` branch of this repository. It only forwards to the new address and keeps old pictures, films and PDFs working. Rebuild it with `python3 tools/publish.py old DIR` when a page is added or a form changes. Never delete it: old links are in posts, emails and PDFs.

## Languages

Every page is in English, Français, Kiswahili and Português (BR). The five desk pages and Anwar Suljić's profile are in Hrvatski too (`i18n/hr.json`), and so are all ten forms (`-hr.html`, listed in `HR_FORMS` in `tools/i18n.py`), the sample layouts, the form dashboards, the fillable PDFs and the profiles of Amini Nshimirimana, Anwar Suljić and Anthony Mwangi Muthee. The English-only profiles (Jackson Dwanga, Mohammed Bajaber, Seb Fisher and their `cv.html`) and Alen Suljić's English and French page each get a separate Croatian copy (`PROFILES` in `tools/i18n.py`, `profile_copy` in `tools/seo.py`): edit the English page and its text in `i18n/hr.json`, never `hr.html` or `cv-hr.html`. Titles of newspaper sources stay as published. Names (people, clubs, Afritech Sports, MatchIQ, WhatsApp, LinkedIn), the email address and the phone number stay as written.

**One address per language for Google** (`tools/seo.py`, runs last in the build): every desk page keeps its English address, which switches language in place, and also gets `fr.html`, `sw.html`, `pt.html` and `hr.html` in its folder, each in that language only with its own title, description and canonical. Titles and descriptions live in `i18n/seo.json`; a new page needs an entry there or the build stops. `sitemap.xml` lists every address with its other languages. Never delete `google8651b71c765154ef.html`: it proves to Google that the site is ours.

- Desk pages and sample layouts switch language in place with the language buttons (or `?lang=fr|pt|sw`).
- Coach, scout and analyst forms, and the player, scout and coach forms in `/forms`, have `-fr`, `-ptbr` and `-sw` copies made by the build from the English form. The Kiswahili fillable PDFs are made from the English PDFs.
- Translations live in `i18n/fr.json`, `i18n/pt.json` and `i18n/sw.json`, keyed by the exact English text. Names kept as written are in `i18n/keep.txt`.

After adding or changing any page, from the repo root:

```
python3 tools/build.py        # site bar + all four languages; stops and lists i18n/missing-<lang>.txt if any text has no translation
python3 tools/check_lang.py   # opens every translated page at 390 px; stops if any English shows or a page is wider than the phone
```

The same two steps run on every pull request (`.github/workflows/languages.yml`). Never publish with missing translations and never ship English inside a translated page.

## Newest first, everywhere (Andrew, 23 Dec 2026)

"Always the new info needs to be on top and the rest descending in that order as otherwise it would not attract repeat visitors, and this applies to the whole website in all languages. That's the rule."

Career steps, match records, match notes, videos and awards on every profile run from the newest to the oldest, coming events first.
Numbered source lists and side-by-side comparison tables keep their set order. Write the English page in that order; the build
carries it to every language.

## "Seen in match" strip (12 Dec 2026)

A player page gets one drawn still from a match, up to three fact chips, "Seen in N matches" and the
source label, but only when a key frame exists for that player (`data/seen-in-match.json`, written by the
automatic pipeline of the Afritech Sports key-moment layer; nobody places players or tags moments by hand).
Under-18 players: only what was seen, no score, rating or value, never the word "failed".
`python3 tools/build.py` inserts it; `python3 tools/test_seen_in_match.py` checks the rules, the four
languages and the 390 px width.
