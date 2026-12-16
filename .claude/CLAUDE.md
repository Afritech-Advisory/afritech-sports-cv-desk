# Afritech Sports: working rule for this repo

Before writing or changing any page, card, dashboard or text in this repo, read
the Afritech Four Sentences (the afritech-four-sentences skill and the
afritech-four-sentences memory file):

1. Who this is for
2. What they get
3. Why they'd believe us
4. The one action we want them to take

Every page's first screen must pass the stranger test: someone outside football
can say who it's for and what to do next. If they would ask "so what do you
actually do?", rewrite before publishing.

When work here shows a sharper way to say one of the four sentences for this
repo's reader, put it to Andrew as a lettered Gatekeeper question. Don't change
the master yourself.

## Commonwealth English (24 Nov 2026)

Afritech Sports writes Commonwealth English, the formal register taught in Kenya
and across the Commonwealth. It is human writing. Read every page, CV and form in
context and judge it on what it says.

- Formal vocabulary, linking words (moreover, consequently), lists of three, long
  measured sentences and the contrasting parallel ("it's not X, it's Y") are
  allowed when every part is specific and true. Cut them only when they are empty.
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

## Andrew decides (Andrew, 13 Dec 2026, "I am the boss")
- Andrew makes the calls on content, tools, order of work and what goes live. Where a choice is open, ask him a Gatekeeper question; don't decide it yourself.
- A template he shares is there to take its ideas, its thought process and its visualisation. Build on them; don't replace them with your own approach.
- Nothing goes on LinkedIn while the work behind it isn't ready. New published content waits in a pull request until he has seen it and merged it.

## Professional standard, no shortcuts (Andrew, 13 Dec 2026, applies to every Afritech repo)
In his words: "we're running a professional outfit here and not a unit in the hood so the standards that have been set and systems that we have developed cannot be ignored, sidestepped or can hallucinations etc be allowed out ... if Claude can't make it then ask Gemini or ChatGPT to do it and send it rather than doing a 3/10 pdf carousel for my LinkedIn pages."
- **Standards and systems are followed, never sidestepped:** every rule, skill, template and check already set applies in full. If one can't be met, stop and say so; don't ship around it.
- **No hallucinations go out:** every fact, number, name and claim comes from a checked source. Anything unconfirmed stays out.
- **Below standard never ships:** if Claude can't make a deliverable to the set standard (for example a LinkedIn PDF carousel to Andrew's template), the work goes to Gemini or ChatGPT and their result is sent instead of a weak one.

## Every desk, equal and easy to find (Andrew, 16 Dec 2026)
In his words: "HNL Juniori desk should be added to all the appropriate language pages not just the Croatian section. All desks get equal treatment across board and should be easy to find and not buried somewhere in and on the website."
- One desk list, same order and wording on every Afritech site and in every language: Intercontinental Cup Desk · U-17 Tournament Desk · 1. HNL Juniori Desk · CV Desk · MatchIQ. It lives in the home site's DESK_LIST (redesign/site_chrome.py) and in DESKS in each shared bar (Tournament Desk src/sitebar.py, CV Desk tools/sitebar.py, MatchIQ assets/sitebar.py). A new desk goes into all four in the same session.
- A desk link on a page in another language opens that desk's copy in the same language where one exists (the CV Desk switches language in place).
- Every desk exists in every language the site offers: the Juniori desk is in English, Croatian, French, Kiswahili and Brazilian Portuguese (hnl-juniori/<lang>/, dictionaries src/i18n/juniori_hr.py and juniori_tr.py; a missing word stops the build and is listed in src/i18n/missing-juniori-<lang>.txt).
