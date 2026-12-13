#!/usr/bin/env python3
"""Generate the animated ASCII name card used at the top of the profile README.

The card is a terminal window with a pure-ASCII "NIMESH" wordmark that prints
line-by-line, followed by a small whoami block and a blinking prompt. It is
self-hosted SVG, so GitHub renders it without any third-party image services.

Requires: pip install pyfiglet
"""
import html
import os

import pyfiglet

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "avi-ascii.svg")

W, H = 370, 384
PAD = 20
TITLEBAR_H = 30
BANNER_X = PAD
BANNER_W = W - 2 * PAD
BANNER_TOP = 72
LINE_H = 15.5
FONT_SIZE = 13.5

BG = "#0d1117"
BG2 = "#111722"
FRAME = "#30363d"
MUTED = "#7d8590"
INK = "#c9d1d9"
GREEN = "#3fb950"
ACCENT = "#22d3ee"

CARD_CSS = """
.bl,.fade{opacity:1;animation:card-in .34s cubic-bezier(.2,.8,.2,1) both}
@keyframes card-in{from{opacity:0;transform:translateY(3px)}to{opacity:1;transform:translateY(0)}}
.cursor{animation:cursor-blink 1.1s steps(2,start) infinite}
@keyframes cursor-blink{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){.bl,.fade,.cursor{animation:none!important;opacity:1!important}}
""".strip()

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
    f'viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc" '
    f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">',
    "<title id=\"title\">Nimesh Upadhyay - ASCII profile card</title>",
    "<desc id=\"desc\">An animated terminal card with an ASCII NIMESH wordmark "
    "and a security engineering whoami block.</desc>",
    f"<style>{CARD_CSS}</style>",
    "<defs>",
    '<linearGradient id="abg" x1="0" y1="0" x2="0" y2="1">',
    f'<stop offset="0" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/>',
    "</linearGradient>",
    "</defs>",
    f'<rect width="{W}" height="{H}" rx="12" fill="url(#abg)"/>',
    f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="none" '
    f'stroke="{FRAME}" stroke-width="1"/>',
    f'<line x1="0" y1="{TITLEBAR_H}" x2="{W}" y2="{TITLEBAR_H}" stroke="{FRAME}"/>',
]

for i, dotcol in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
    parts.append(f'<circle cx="{PAD + i * 16}" cy="{TITLEBAR_H / 2}" r="5" fill="{dotcol}"/>')

parts.append(
    f'<text x="{W/2}" y="{TITLEBAR_H/2 + 4}" fill="{MUTED}" font-size="12" '
    f'text-anchor="middle">nimesh@github: ~$ ./profile.sh</text>'
)

art = pyfiglet.figlet_format("NIMESH", font="big").rstrip("\n").splitlines()
while art and not art[-1].strip():
    art.pop()
width = max(len(line) for line in art)
art = [line.ljust(width) for line in art]

for i, line in enumerate(art):
    baseline = BANNER_TOP + i * LINE_H + FONT_SIZE
    begin = 0.30 + i * 0.09
    parts.append(
        f'<text class="bl" style="animation-delay:{begin:.2f}s" xml:space="preserve" '
        f'x="{BANNER_X}" y="{baseline:.1f}" fill="{INK}" font-size="{FONT_SIZE}" '
        f'textLength="{BANNER_W}" lengthAdjust="spacing">{html.escape(line, quote=False)}</text>'
    )

parts.append(
    f'<line x1="{PAD}" y1="190" x2="{W-PAD}" y2="190" stroke="{FRAME}" '
    f'stroke-opacity="0.7"/>'
)


def fade(inner, begin):
    return f'<g class="fade" style="animation-delay:{begin:.2f}s">{inner}</g>'


parts.append(
    fade(
        f'<text x="{PAD}" y="218" font-size="11.5">'
        f'<tspan fill="{GREEN}">nimesh@github:~$</tspan>'
        f'<tspan fill="{INK}"> whoami</tspan></text>',
        1.20,
    )
)
parts.append(
    fade(
        f'<text x="{PAD}" y="242" fill="{MUTED}" font-size="11">'
        f'security engineer &#183; osint &#183; threat detection</text>',
        1.42,
    )
)
parts.append(
    fade(
        f'<text x="{PAD}" y="264" fill="{MUTED}" font-size="11">'
        f'building evidence-first security tools</text>',
        1.58,
    )
)
parts.append(
    fade(
        f'<text x="{PAD}" y="298" font-size="11.5">'
        f'<tspan fill="{GREEN}">nimesh@github:~$</tspan></text>'
        f'<rect class="cursor" style="animation-delay:1.80s" x="132" y="286" '
        f'width="7" height="13" fill="{INK}"/>',
        1.80,
    )
)
parts.append(
    f'<text x="{PAD}" y="348" fill="{MUTED}" font-size="10" opacity="0.8">'
    f'// osint-framework &#183; anomaly_hunter_universal</text>'
)

parts.append("</svg>")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("".join(parts))

print(f"wrote {OUT} ({width} banner columns)")
