# Afritech Sports: working rules for this repo

## Afritech Sports, every repository (short form, Andrew's yes 24 Dec 2026)
- Andrew decides on content, tools, order of work and what goes live. Where a choice is open, ask him a lettered Gatekeeper question; don't decide it yourself.
- A template he shares is there for its ideas, its thought process and its visualisation. Build on it; don't replace it with your own approach.
- New published content waits in a pull request until he has seen it and merged it. Nothing goes on LinkedIn while the work behind it isn't ready.
- Every rule, skill, template and check already set applies in full. If one can't be met, stop and say so; don't ship around it.
- Every fact, number, name and claim comes from a checked source. Anything unconfirmed stays out.
- If Claude can't make a deliverable to the set standard (for example a LinkedIn PDF carousel to his template), the work goes to Gemini or ChatGPT and their result is sent. Nothing weak ships.
- Before writing or changing any page, card, dashboard or text, read the Four Sentences (the afritech-four-sentences skill and memory file): who it's for, what they get, why they'd believe us, the one action. Every page's first screen passes the stranger test: someone outside football can say who it's for and what to do next. If not, rewrite before publishing. There is no fixed set: ask Andrew for the four sentences on every task as lettered Gatekeeper questions, and his answers are the sentences for that piece (question 22A, 25 Dec 2026). A sharper sentence, or a change to the standard itself, also goes to him as a lettered Gatekeeper question.

## Commonwealth English (24 Nov 2026)

Afritech Sports writes Commonwealth English, the formal register taught in Kenya
and across the Commonwealth. It is human writing. Read every page, CV and form in
context and judge it on what it says.

- Formal vocabulary, linking words (moreover, consequently), lists of three and long
  measured sentences are allowed when every part is specific and true. Cut them only
  when they are empty.
- The contrasting parallel ("it's not X, it's Y") is banned everywhere (Andrew,
  24 Dec 2026).
- Never roughen text to look human: no slang, no deliberate errors, no chopping a
  long sentence that carries one line of thought.
- Never flag, reject or run anyone's writing (players, parents, coaches, scouts,
  analysts) through an AI detector. Their own English is kept as written.
- Hype words stay out (tapestry, game-changer, unlock, leverage, seamless). Em
  dashes stay out unless Andrew lifts that rule.
- Full rules: the afritech-anti-ai-writing-os and afritech-editor skills.

## Brand (Andrew, settled 3 Dec 2026; replaces the 29 Nov v6 colours)
- One main colour, Afritech logo navy #041448, and one accent, Afritech blue #006CD2. Montserrat only (never Inter). The Afritech logo on every visual. No further palette changes. No orange, teal, gold or green accents.
- Never plain white or plain black backgrounds. Light areas use tints (#EEF1F7 page, #E4EAF3 cards, #E6F0FA blue band); dark areas use logo navy #041448, with surfaces on navy as white at 6 to 10 % opacity.
- Blue text on light tints is #0059AD; blue text on navy is #7DB8F2 (never #006CD2 as text on navy: 3.4:1); button text on blue is white. All text passes WCAG AA.
- Montserrat is embedded in every page (SIL OFL 1.1, latin, weights 400 to 800), so offline dashboards stay self-contained.
- Chart series colours, the red error and loss state, the amber "to fill" markers on sample templates and photo backgrounds are kept for meaning.
- The shared top bar (sitebar.py) carries a small "brand fixes v7" block that every page gets.

## Motion system (3 Dec 2026)

Before designing, generating or animating anything, read MOTION.md in full.

Every colour, font, timing and motion value comes from that file.

The file sets the look, not the ambition. When I say go all out, go all out.

If something I ask for is not covered there, ask me rather than choosing for yourself.

When you have finished, check your own frames against MOTION.md, fix what fails, and only then show me.

- The block above is Charlie Hills' read-first rule from brand-intake (charlie947/motion-graphics-skills, MIT), word for word.
- brand.md and MOTION.md here are copies. The master pair and the build script live in Afritech-Sports-Technology (`skills/motion-graphics/`); change the master there and rebuild with `--also`, never these copies by hand. The same goes for the 15 motion skills in `.claude/skills/`.
- Player cards, share images and any animated CV or desk page follow MOTION.md; the brand colour rules above stay in force.

## Every desk, equal and easy to find (Andrew, 16 Dec 2026)
In his words: "HNL Juniori desk should be added to all the appropriate language pages not just the Croatian section. All desks get equal treatment across board and should be easy to find and not buried somewhere in and on the website."
- One desk list, same order and wording on every Afritech site and in every language: Intercontinental Cup Desk · U-17 Tournament Desk · 1. HNL Juniori Desk · CV Desk · MatchIQ. It lives in the home site's DESK_LIST (redesign/site_chrome.py) and in DESKS in each shared bar (Tournament Desk src/sitebar.py, CV Desk tools/sitebar.py, MatchIQ assets/sitebar.py). A new desk goes into all four in the same session.
- A desk link on a page in another language opens that desk's copy in the same language where one exists (the CV Desk switches language in place).
- Every desk exists in every language the site offers: the Juniori desk is in English, Croatian, French, Kiswahili and Brazilian Portuguese (hnl-juniori/<lang>/, dictionaries src/i18n/juniori_hr.py and juniori_tr.py; a missing word stops the build and is listed in src/i18n/missing-juniori-<lang>.txt).
