"""One Afritech Sports look on every CV Desk page (Andrew, 21 Dec 2026: "the CV desk is a different color from the
rest of the website"). Brand rules settled 3 Dec 2026: logo navy #041448, one accent #006CD2, tints #EEF1F7 / #E4EAF3 /
#E6F0FA, blue text on tints #0059AD, blue text on navy #7DB8F2, Montserrat only.

tools/build.py runs apply() on every page it writes, last, so the palette cannot drift:
1. the old green and navy (29 Nov 2026 palette) become the brand blue and navy;
2. the old typefaces become Montserrat;
3. the phone's dark mode no longer repaints the page (it brought teal, orange and grey-navy grounds that the home
   site and MatchIQ never show), so every visitor sees the same colours.
Running it twice changes nothing. Colours inside images, chart series and the red alert state are left alone."""
import re

HEX = {"1B2C55": "041448", "0E1B3F": "041448", "0A1638": "041448", "13254F": "182757",
       "16843D": "006CD2", "106A30": "0059AD", "7FD39B": "7DB8F2", "EAF4EE": "E6F0FA", "E7F5F3": "E6F0FA",
       "14294A": "041448",  # grey navy on the CV headers
       "F2F5F9": "EEF1F7", "EDF3F7": "EEF1F7", "EEF3F7": "EEF1F7", "F3F6F9": "EEF1F7",  # page tints
       "D5F2EE": "E6F0FA", "D5F3EF": "E6F0FA", "FBEFC9": "E6F0FA",  # teal and gold bands
       "D99A1E": "7DB8F2"}  # gold accent
RGB = {"16,106,48": "0,89,173", "22,132,61": "0,108,210", "27,44,85": "4,20,72", "14,27,63": "4,20,72",
       "127,211,155": "125,184,242", "233,196,106": "125,184,242"}
_hex = re.compile(r"#(" + "|".join(HEX) + r")\b", re.I)
_rgb = re.compile(r"(rgba?\(\s*)(\d+)\s*,\s*(\d+)\s*,\s*(\d+)")
_style = re.compile(r"(<style[^>]*>)(.*?)(</style>)", re.S)
_dark = re.compile(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{")
_fonts = re.compile(r"""(["'])(?:Barlow Condensed|Source Sans 3)\1""")
_segoe = re.compile(r"""font-family:\s*"Segoe UI Variable",\s*"Segoe UI",\s*Roboto""")
_jsdark = re.compile(r'if \(window\.matchMedia && window\.matchMedia\("\(prefers-color-scheme: dark\)"\)\.matches\)\{[^{}]*\}\n?')  # chart colours for dark mode
CONTROLS = ('<style id="afs-brand-v7">:root{color-scheme:light}'
            "button,input,select,textarea{font-family:Montserrat,-apple-system,\"Segoe UI\",Roboto,Arial,sans-serif}</style>")


def _drop_dark(css):
    while True:
        m = _dark.search(css)
        if not m:
            return css
        depth, i = 1, m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(css[i], 0)
            i += 1
        css = css[: m.start()] + css[i:]


def _css(m):
    css = _drop_dark(m[2])
    css = _fonts.sub('"Montserrat"', css)
    css = _segoe.sub('font-family:Montserrat,"Segoe UI",Roboto', css)
    return m[1] + css + m[3]


def apply(html):
    html = re.sub(r'<style id="afs-brand-v7">.*?</style>', "", html, flags=re.S)
    html = _style.sub(_css, html)
    html = _jsdark.sub("", html)
    html = _hex.sub(lambda m: "#" + HEX[m[1].upper()], html)
    html = _rgb.sub(lambda m: m[1] + RGB.get(",".join(m.group(2, 3, 4)), ",".join(m.group(2, 3, 4)))
                    if ",".join(m.group(2, 3, 4)) in RGB else m[0], html)
    i = html.rfind("</head>", 0, html.find("<body") if "<body" in html else None)
    return html[:i] + CONTROLS + html[i:] if i >= 0 else html
