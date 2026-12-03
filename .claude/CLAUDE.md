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

## Brand colours (Andrew, 29 Nov 2026)
- Same rule as the home site (afritechsports.github.io, CLAUDE.md "Brand rules"): one main colour, Afritech navy #1B2C55, and one accent, Afritech green #16843D. No orange, teal, gold or blue accents.
- Never plain white or plain black backgrounds. Light areas use tints (#EEF1F7 page, #E4EAF3 cards, #EAF4EE green band); dark areas use deep navy #0E1B3F.
- Green text on light tints is #106A30; green text on navy is #7FD39B; button text on green is white. All text passes WCAG AA.
- Chart series colours, the red error and loss state and the amber "to fill" markers on sample templates are kept for meaning.
- The shared top bar (sitebar.py) carries a small "brand fixes v6" block that every page gets.

## Motion system (3 Dec 2026)

Before designing, generating or animating anything, read MOTION.md in full.

Every colour, font, timing and motion value comes from that file.

The file sets the look, not the ambition. When I say go all out, go all out.

If something I ask for is not covered there, ask me rather than choosing for yourself.

When you have finished, check your own frames against MOTION.md, fix what fails, and only then show me.

- The block above is Charlie Hills' read-first rule from brand-intake (charlie947/motion-graphics-skills, MIT), word for word.
- brand.md and MOTION.md here are copies. The master pair and the build script live in Afritech-Sports-Technology (`skills/motion-graphics/`); change the master there and rebuild with `--also`, never these copies by hand. The same goes for the 15 motion skills in `.claude/skills/`.
- Player cards, share images and any animated CV or desk page follow MOTION.md; the brand colour rules above stay in force.
