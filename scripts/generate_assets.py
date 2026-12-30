#!/usr/bin/env python3
"""Generate theme-aware portfolio-ii-styled SVG plates for github.com/telga."""

from pathlib import Path
from xml.etree import ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": {
        "bg": "#f3f1eb",
        "bg_raised": "#eae7de",
        "fg": "#16150f",
        "muted": "#524f47",
        "faint": "#6b675d",
        "border": "#d9d5c8",
        "grid": "#e3dfd3",
        "accent": "#ee0115",
        "accent_soft": "#fde2e5",
        "shadow": "#d4cfc1",
        "shadow_accent": "#ee0115",
        "pill_bg": "#16150f",
        "pill_fg": "#f3f1eb",
    },
    "dark": {
        "bg": "#0e0e0c",
        "bg_raised": "#191815",
        "fg": "#f0eee6",
        "muted": "#b8b3a6",
        "faint": "#8f8a7d",
        "border": "#2a2823",
        "grid": "#1a1915",
        "accent": "#ee0115",
        "accent_soft": "#2b0a0e",
        "shadow": "#24221d",
        "shadow_accent": "#ee0115",
        "pill_bg": "#f0eee6",
        "pill_fg": "#0e0e0c",
    },
}

SERIF = "'Zen Old Mincho', 'Hiragino Mincho ProN', 'Yu Mincho', Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, 'SF Mono', 'Cascadia Code', 'JetBrains Mono', Menlo, Consolas, monospace"


def crop_corners(w: int, h: int, pad: int, arm: int, color: str) -> str:
    x1, y1, x2, y2 = pad, pad, w - pad, h - pad
    return (
        f'<g stroke="{color}" stroke-width="1.25" fill="none">'
        f'<path d="M{x1} {y1 + arm} V{y1} H{x1 + arm}"/>'
        f'<path d="M{x2 - arm} {y1} H{x2} V{y1 + arm}"/>'
        f'<path d="M{x1} {y2 - arm} V{y2} H{x1 + arm}"/>'
        f'<path d="M{x2 - arm} {y2} H{x2} V{y2 - arm}"/>'
        f"</g>"
    )


def reg_cross(cx: float, cy: float, r: float, color: str) -> str:
    return (
        f'<g stroke="{color}" stroke-width="1" fill="none">'
        f'<line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}"/>'
        f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}"/>'
        f"</g>"
    )


def build_hero(t: dict[str, str], mode: str) -> str:
    w, h = 880, 292
    # Drafting constellation inside the right specimen window
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Brian Nguyen — Software engineer in Calgary and Tokyo">
  <defs>
    <pattern id="grid24-{mode}" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <pattern id="grid12-{mode}" width="12" height="12" patternUnits="userSpaceOnUse">
      <path d="M 12 0 L 0 0 0 12" fill="none" stroke="{t['grid']}" stroke-width="0.75"/>
    </pattern>
  </defs>
  <style>
    .serif {{ font-family: {SERIF}; }}
    .mono {{ font-family: {MONO}; font-variant-numeric: tabular-nums; }}
    .blink {{ animation: caret 1.15s steps(1, end) infinite; }}
    .pulse {{ animation: nowpulse 2.6s ease-in-out infinite; }}
    @keyframes caret {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes nowpulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .blink, .pulse {{ animation: none; opacity: 1; }}
    }}
  </style>

  <!-- Warm paper base + 24px graph paper -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="1" y="1" width="{w - 2}" height="250" fill="url(#grid24-{mode})"/>

  <!-- Red registration crop corners on drafting area -->
  {crop_corners(w, 252, 10, 9, t['accent'])}
  {reg_cross(440, 14, 4, t['faint'])}
  {reg_cross(14, 126, 4, t['faint'])}
  {reg_cross(866, 126, 4, t['faint'])}

  <!-- Top eyebrow metadata row -->
  <rect x="28" y="24" width="6" height="6" fill="{t['accent']}"/>
  <text x="42" y="30.5" class="mono" font-size="10.5" letter-spacing="1.4" fill="{t['muted']}">SOFTWARE ENGINEER <tspan fill="{t['faint']}">/</tspan> CALGARY · TOKYO</text>

  <text x="852" y="30.5" text-anchor="end" class="mono" font-size="10" letter-spacing="1.1" fill="{t['faint']}"><tspan fill="{t['accent']}">FIG. 00</tspan>  ·  51.05°N 114.07°W  ·  ED. II</text>

  <!-- Faint Japanese margin mark -->
  <text x="28" y="64" class="serif" font-size="11" letter-spacing="2.2" fill="{t['faint']}">グエン・ブライアン</text>

  <!-- Oversized editorial wordmark -->
  <text x="26" y="128" class="serif" font-size="60" font-weight="700" letter-spacing="-2.4" fill="{t['fg']}">brian<tspan fill="{t['accent']}" font-size="46" dy="-4" dx="-4">・</tspan><tspan dy="4" dx="-6">nguyen</tspan></text>

  <!-- Editorial intro & concise bio -->
  <text x="28" y="165" class="serif" font-size="17" font-weight="500" fill="{t['fg']}">building (and occasionally designing) kinda cool things.</text>
  <text x="28" y="193" class="mono" font-size="11" fill="{t['muted']}"><tspan fill="{t['accent']}">›</tspan> founder @ kufuu consulting  <tspan fill="{t['faint']}">·</tspan>  swe @ hikari mesh  <tspan fill="{t['faint']}">·</tspan>  mru cis</text>
  <text x="28" y="213" class="mono" font-size="10.5" fill="{t['faint']}">nearly a decade of poking at software &amp; hardware — by trial and plenty of error.</text>

  <!-- Right-side specimen object: BrianOS / Now constellation plate with hard offset shadow -->
  <g transform="translate(612, 50)">
    <!-- Hard offset shadow (no blur) -->
    <rect x="5" y="5" width="236" height="170" fill="{t['accent']}" opacity="0.9"/>
    <!-- Plate body -->
    <rect x="0" y="0" width="236" height="170" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1.2"/>
    <rect x="1" y="21" width="234" height="148" fill="url(#grid12-{mode})"/>

    <!-- Window titlebar -->
    <rect x="0" y="0" width="236" height="21" fill="{t['bg_raised']}" stroke="{t['fg']}" stroke-width="1.2"/>
    <circle cx="11" cy="10.5" r="2.6" fill="{t['accent']}"/>
    <circle cx="20" cy="10.5" r="2.6" fill="{t['faint']}"/>
    <circle cx="29" cy="10.5" r="2.6" fill="{t['faint']}"/>
    <text x="226" y="14" text-anchor="end" class="mono" font-size="8.5" letter-spacing="1" fill="{t['muted']}">BRIAN・OS  /  NOW</text>

    <!-- Construction geometry (/now constellation motif) -->
    <g transform="translate(118, 92)">
      <circle cx="0" cy="0" r="52" fill="none" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="0" cy="0" r="34" fill="none" stroke="{t['border']}" stroke-width="0.9" stroke-dasharray="2 3"/>
      <ellipse cx="0" cy="0" rx="52" ry="18" fill="none" stroke="{t['border']}" stroke-width="0.8"/>
      <line x1="-62" y1="0" x2="62" y2="0" stroke="{t['border']}" stroke-width="0.7"/>
      <line x1="0" y1="-58" x2="0" y2="58" stroke="{t['border']}" stroke-width="0.7"/>

      <!-- Red active relationship chords -->
      <line x1="-28" y1="-22" x2="26" y2="-14" stroke="{t['accent']}" stroke-width="1.2"/>
      <line x1="26" y1="-14" x2="14" y2="28" stroke="{t['accent']}" stroke-width="1" stroke-dasharray="2 2"/>
      <line x1="-28" y1="-22" x2="-34" y2="18" stroke="{t['muted']}" stroke-width="0.9"/>
      <line x1="-34" y1="18" x2="14" y2="28" stroke="{t['muted']}" stroke-width="0.8"/>

      <!-- Nodes -->
      <circle cx="-28" cy="-22" r="4" fill="{t['accent']}"/>
      <circle cx="-28" cy="-22" r="7.5" fill="none" stroke="{t['accent']}" stroke-width="0.9"/>
      <text x="-38" y="-31" text-anchor="end" class="mono" font-size="8.5" font-weight="700" fill="{t['fg']}">kufuu</text>

      <circle cx="26" cy="-14" r="3.8" fill="{t['accent']}"/>
      <text x="34" y="-16" class="mono" font-size="8.5" font-weight="700" fill="{t['fg']}">loki</text>

      <circle cx="-34" cy="18" r="2.8" fill="{t['fg']}"/>
      <text x="-41" y="21" text-anchor="end" class="mono" font-size="8" fill="{t['muted']}">hikari</text>

      <circle cx="14" cy="28" r="2.8" fill="{t['fg']}"/>
      <text x="22" y="31" class="mono" font-size="8" fill="{t['muted']}">fold</text>

      <circle cx="-2" cy="-42" r="2.2" fill="{t['faint']}"/>
      <circle cx="44" cy="8" r="2.2" fill="{t['faint']}"/>
      <circle cx="-12" cy="40" r="2.2" fill="{t['faint']}"/>
    </g>

    <!-- Bottom corner telemetry inside specimen -->
    <text x="10" y="160" class="mono" font-size="8" fill="{t['muted']}">&gt; active<tspan class="blink" fill="{t['accent']}">_</tspan></text>
    <text x="226" y="160" text-anchor="end" class="mono" font-size="8" fill="{t['faint']}">n=04 · θ 152°</text>
  </g>

  <!-- Vim-style status line at bottom (exact portfolio-ii home motif) -->
  <line x1="0" y1="252" x2="{w}" y2="252" stroke="{t['fg']}" stroke-width="1.2"/>
  <rect x="1" y="252.5" width="{w - 2}" height="38.5" fill="{t['bg_raised']}"/>
  <rect x="1" y="252.5" width="84" height="38.5" fill="{t['pill_bg']}"/>
  <text x="43" y="275.5" text-anchor="middle" class="mono" font-size="10" font-weight="700" letter-spacing="1.6" fill="{t['pill_fg']}">NORMAL</text>

  <rect x="100" y="268.5" width="6.5" height="6.5" fill="{t['accent']}" class="pulse"/>
  <text x="114" y="275.5" class="mono" font-size="10" font-weight="700" letter-spacing="1" fill="{t['accent']}">NOW</text>
  <text x="148" y="275.5" class="mono" font-size="10.5" fill="{t['fg']}">shipping kufuu.ca  <tspan fill="{t['faint']}">·</tspan>  hardening loki worker sandbox  <tspan fill="{t['faint']}">·</tspan>  hikari mesh</text>

  <text x="862" y="275.5" text-anchor="end" class="mono" font-size="10" letter-spacing="0.8" fill="{t['faint']}">TELGA  <tspan fill="{t['border']}">|</tspan>  MT</text>
</svg>'''


def work_plate_shell(
    t: dict[str, str],
    mode: str,
    idx: str,
    tag: str,
    title: str,
    summary: str,
    spec: str,
    diagram_svg: str,
    aria: str,
) -> str:
    w, h = 432, 232
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{aria}">
  <defs>
    <pattern id="g16-{idx}-{mode}" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="{t['grid']}" stroke-width="0.8"/>
    </pattern>
  </defs>
  <style>
    .serif {{ font-family: {SERIF}; }}
    .mono {{ font-family: {MONO}; font-variant-numeric: tabular-nums; }}
  </style>

  <!-- Hard offset printed shadow -->
  <rect x="4" y="4" width="{w - 5}" height="{h - 5}" fill="{t['shadow']}"/>
  <!-- Main plate -->
  <rect x="0.5" y="0.5" width="{w - 5}" height="{h - 5}" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>

  <!-- Top metadata bar -->
  <text x="16" y="23" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['accent']}">{idx} <tspan fill="{t['faint']}" font-weight="400">/ 04</tspan></text>
  <text x="{w - 22}" y="23" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1" fill="{t['muted']}">{tag}  <tspan fill="{t['accent']}" font-weight="700">↗</tspan></text>
  <line x1="1" y1="33" x2="{w - 5}" y2="33" stroke="{t['border']}" stroke-width="1"/>

  <!-- Specimen diagram inset -->
  <g transform="translate(15, 43)">
    <rect x="0" y="0" width="397" height="102" fill="{t['bg_raised']}" stroke="{t['border']}" stroke-width="1"/>
    <rect x="0.5" y="0.5" width="396" height="101" fill="url(#g16-{idx}-{mode})"/>
    <!-- Tiny red crop corners on specimen -->
    <path d="M4 11 V4 H11 M386 98 H393 V91" fill="none" stroke="{t['accent']}" stroke-width="1"/>
    {diagram_svg}
  </g>

  <!-- Title, summary, spec -->
  <text x="16" y="172" class="serif" font-size="20" font-weight="700" letter-spacing="-0.4" fill="{t['fg']}">{title}</text>
  <text x="16" y="192" class="mono" font-size="10.2" fill="{t['muted']}">{summary}</text>
  <line x1="16" y1="202" x2="412" y2="202" stroke="{t['border']}" stroke-width="0.8" stroke-dasharray="2 3"/>
  <text x="16" y="216" class="mono" font-size="9" letter-spacing="0.8" fill="{t['faint']}">{spec}</text>
</svg>'''


def diagram_kufuu(t: dict[str, str]) -> str:
    # Kufuu architecture: kufuu.ca + ops portal (Typst/Documenso) + social -> HUMAN GATE -> SHIP
    return f'''
    <g font-family="{MONO}">
      <!-- Left input nodes -->
      <rect x="16" y="14" width="112" height="22" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>
      <text x="24" y="28" font-size="8.5" font-weight="700" fill="{t['fg']}">KUFUU.CA</text>
      <text x="122" y="28" text-anchor="end" font-size="7.5" fill="{t['faint']}">SSR</text>

      <rect x="16" y="42" width="112" height="22" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>
      <text x="24" y="56" font-size="8.5" font-weight="700" fill="{t['fg']}">OPS PORTAL</text>
      <text x="122" y="56" text-anchor="end" font-size="7.5" fill="{t['faint']}">TYPST</text>

      <rect x="16" y="70" width="112" height="22" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>
      <text x="24" y="84" font-size="8.5" font-weight="700" fill="{t['fg']}">SOCIAL OPS</text>
      <text x="122" y="84" text-anchor="end" font-size="7.5" fill="{t['faint']}">SCHED</text>

      <!-- Wiring lines -->
      <path d="M128 25 H150 V53 H170 M128 53 H170 M128 81 H150 V53" fill="none" stroke="{t['muted']}" stroke-width="1"/>
      <polygon points="170,50 175,53 170,56" fill="{t['muted']}"/>

      <!-- Center focal red-accented HUMAN GATE box with hard offset shadow -->
      <rect x="179" y="34" width="114" height="44" fill="{t['accent']}"/>
      <rect x="176" y="31" width="114" height="44" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="1.3"/>
      <rect x="183" y="39" width="5" height="5" fill="{t['accent']}"/>
      <text x="193" y="45" font-size="8.5" font-weight="700" fill="{t['fg']}">HUMAN GATE</text>
      <text x="183" y="58" font-size="7.5" fill="{t['muted']}">ai drafts · human</text>
      <text x="183" y="68" font-size="7.5" fill="{t['accent']}">approves (403 guard)</text>

      <!-- Output arrow & shipped box -->
      <line x1="290" y1="53" x2="314" y2="53" stroke="{t['fg']}" stroke-width="1"/>
      <polygon points="313,50 318,53 313,56" fill="{t['fg']}"/>

      <rect x="319" y="34" width="64" height="38" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>
      <text x="351" y="50" text-anchor="middle" font-size="8" font-weight="700" fill="{t['fg']}">SIGNED</text>
      <text x="351" y="62" text-anchor="middle" font-size="7.2" fill="{t['muted']}">DOCUMENSO</text>
    </g>'''


def diagram_loki(t: dict[str, str]) -> str:
    # Faithful miniature of LokiDiagram.astro
    return f'''
    <g font-family="{MONO}">
      <!-- Left clients -->
      <rect x="14" y="13" width="76" height="20" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="52" y="26" text-anchor="middle" font-size="7.6" font-weight="700" fill="{t['fg']}">VOICE · STT</text>

      <rect x="14" y="41" width="76" height="20" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="52" y="54" text-anchor="middle" font-size="7.6" font-weight="700" fill="{t['fg']}">DESK · G13</text>

      <rect x="14" y="69" width="76" height="20" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="52" y="82" text-anchor="middle" font-size="7.4" font-weight="700" fill="{t['fg']}">FOLD · CAM</text>

      <!-- Arrows to LOKI CORE -->
      <path d="M90 23 H106 V51 H118 M90 51 H118 M90 79 H106 V51" fill="none" stroke="{t['muted']}" stroke-width="0.9"/>

      <!-- LOKI CORE (accent shadow) -->
      <rect x="122" y="32" width="92" height="42" fill="{t['accent']}"/>
      <rect x="119" y="29" width="92" height="42" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="1.2"/>
      <text x="165" y="45" text-anchor="middle" font-size="8.5" font-weight="700" fill="{t['fg']}">LOKI CORE</text>
      <text x="165" y="56" text-anchor="middle" font-size="7.2" fill="{t['muted']}">router · tool gate</text>
      <text x="165" y="65" text-anchor="middle" font-size="7" fill="{t['accent']}">no direct shell</text>

      <!-- Arrow to Sandbox group -->
      <line x1="211" y1="50" x2="238" y2="50" stroke="{t['fg']}" stroke-width="1"/>
      <polygon points="237,47 242,50 237,53" fill="{t['fg']}"/>

      <!-- Dashed BWRAP SANDBOX container -->
      <rect x="244" y="10" width="139" height="82" fill="none" stroke="{t['muted']}" stroke-width="0.9" stroke-dasharray="3 2"/>
      <text x="251" y="23" font-size="6.8" letter-spacing="0.5" fill="{t['faint']}">BWRAP SANDBOX · NO KEYS</text>

      <rect x="252" y="30" width="123" height="16" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="259" y="41" font-size="7.4" fill="{t['fg']}">WORKER 01 <tspan fill="{t['faint']}">· claude</tspan></text>

      <rect x="252" y="50" width="123" height="16" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="259" y="61" font-size="7.4" fill="{t['fg']}">WORKER 02 <tspan fill="{t['faint']}">· codex</tspan></text>

      <rect x="252" y="70" width="123" height="14" fill="{t['bg_raised']}" stroke="{t['border']}" stroke-width="0.8"/>
      <text x="259" y="80" font-size="6.8" fill="{t['muted']}">git worktree · relay gate</text>
    </g>'''


def diagram_portfolio(t: dict[str, str]) -> str:
    # BrianOS windowed desktop + /now drafting sphere + EN/JA stamp
    return f'''
    <g font-family="{MONO}">
      <!-- Left: mini BrianOS window -->
      <rect x="21" y="17" width="174" height="72" fill="{t['shadow']}"/>
      <rect x="18" y="14" width="174" height="72" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>
      <rect x="18" y="14" width="174" height="15" fill="{t['fg']}"/>
      <circle cx="26" cy="21.5" r="2" fill="{t['accent']}"/>
      <circle cx="33" cy="21.5" r="2" fill="{t['muted']}"/>
      <text x="185" y="24.5" text-anchor="end" font-size="7.2" fill="{t['bg']}">terminal — brian・os</text>
      <text x="26" y="42" font-size="7.6" fill="{t['accent']}">$</text>
      <text x="35" y="42" font-size="7.6" fill="{t['fg']}">neofetch --ed=ii</text>
      <text x="26" y="55" font-size="7.2" fill="{t['muted']}">pages   /work /now /os</text>
      <text x="26" y="67" font-size="7.2" fill="{t['muted']}">locale  en · 日本語 (parity)</text>
      <text x="26" y="79" font-size="7.2" fill="{t['faint']}">mode    macro restraint</text>

      <!-- Connector dashed line -->
      <line x1="192" y1="50" x2="226" y2="50" stroke="{t['border']}" stroke-width="1" stroke-dasharray="2 2"/>

      <!-- Right: /now constellation plate -->
      <g transform="translate(284, 51)">
        <circle cx="0" cy="0" r="34" fill="none" stroke="{t['fg']}" stroke-width="0.9"/>
        <circle cx="0" cy="0" r="20" fill="none" stroke="{t['border']}" stroke-width="0.8" stroke-dasharray="2 2"/>
        <line x1="-42" y1="0" x2="42" y2="0" stroke="{t['border']}" stroke-width="0.7"/>
        <line x1="0" y1="-40" x2="0" y2="40" stroke="{t['border']}" stroke-width="0.7"/>
        <line x1="-18" y1="-12" x2="16" y2="10" stroke="{t['accent']}" stroke-width="1.1"/>
        <circle cx="-18" cy="-12" r="3.2" fill="{t['accent']}"/>
        <circle cx="16" cy="10" r="2.6" fill="{t['fg']}"/>
        <circle cx="12" cy="-18" r="2.2" fill="{t['muted']}"/>
        <circle cx="-12" cy="18" r="2.2" fill="{t['faint']}"/>
      </g>

      <!-- Stamp top-right -->
      <rect x="336" y="14" width="48" height="17" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="0.9"/>
      <text x="360" y="25.5" text-anchor="middle" font-size="7.5" font-weight="700" fill="{t['accent']}">EN / JA</text>
      <text x="384" y="88" text-anchor="end" font-size="7" fill="{t['faint']}">67 nodes · /now</text>
    </g>'''


def diagram_fold_client(t: dict[str, str]) -> str:
    # Dual object: Left = FoldKBM unfolded Android split screen; Right = Shared Payload CMS multi-site
    return f'''
    <g font-family="{MONO}">
      <!-- Left half: Unfolded FoldKBM device -->
      <rect x="18" y="13" width="144" height="76" rx="3" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1.1"/>
      <line x1="18" y1="45" x2="162" y2="45" stroke="{t['accent']}" stroke-width="1" stroke-dasharray="3 2"/>
      <text x="90" y="31" text-anchor="middle" font-size="7.5" fill="{t['faint']}">TARGET APP · STREAM</text>
      <!-- Lower control surface: joystick + buttons + trackpad -->
      <circle cx="44" cy="67" r="13" fill="none" stroke="{t['fg']}" stroke-width="1"/>
      <circle cx="47" cy="64" r="3.5" fill="{t['accent']}"/>
      <rect x="68" y="55" width="44" height="24" fill="{t['bg_raised']}" stroke="{t['border']}" stroke-width="0.9"/>
      <text x="90" y="69.5" text-anchor="middle" font-size="6.8" fill="{t['muted']}">uinput</text>
      <circle cx="130" cy="61" r="4.5" fill="none" stroke="{t['fg']}" stroke-width="0.9"/>
      <circle cx="144" cy="67" r="4.5" fill="none" stroke="{t['fg']}" stroke-width="0.9"/>
      <circle cx="130" cy="75" r="4.5" fill="none" stroke="{t['muted']}" stroke-width="0.9"/>
      <text x="156" y="23" text-anchor="end" font-size="6.5" fill="{t['accent']}">33/33</text>

      <!-- Divider -->
      <line x1="182" y1="14" x2="182" y2="88" stroke="{t['border']}" stroke-width="1"/>

      <!-- Right half: Shared Payload CMS -> 2 storefronts -->
      <rect x="200" y="14" width="74" height="24" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="237" y="29" text-anchor="middle" font-size="7.5" font-weight="700" fill="{t['fg']}">SITE A · LIVE</text>

      <rect x="200" y="64" width="74" height="24" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="0.9"/>
      <text x="237" y="79" text-anchor="middle" font-size="7.5" font-weight="700" fill="{t['fg']}">SITE B · CMS</text>

      <path d="M274 26 H290 V51 H304 M274 76 H290 V51" fill="none" stroke="{t['muted']}" stroke-width="1"/>

      <rect x="307" y="34" width="76" height="38" fill="{t['shadow']}"/>
      <rect x="304" y="31" width="76" height="38" fill="{t['bg']}" stroke="{t['fg']}" stroke-width="1"/>
      <rect x="310" y="37" width="4.5" height="4.5" fill="{t['accent']}"/>
      <text x="319" y="42.5" font-size="7.5" font-weight="700" fill="{t['fg']}">PAYLOAD 3</text>
      <text x="310" y="54" font-size="6.8" fill="{t['muted']}">neon postgres</text>
      <text x="310" y="63" font-size="6.8" fill="{t['faint']}">revalidated cdn</text>
    </g>'''


def build_ledger(t: dict[str, str], mode: str) -> str:
    w, h = 880, 296
    timeline = [
        ("2026 — NOW", True, "Kufuu Consulting", "founder · custom software &amp; workflow automation · calgary"),
        ("2026 — NOW", True, "Hikari Mesh", "software engineer · mobility &amp; internal tooling · tokyo / remote"),
        ("2026.01–05", False, "Jetset Inc.", "software engineer intern · tokyo / kamakura"),
        ("2019 — NOW", True, "Smile of Compassion", "full-stack developer · non-profit platform · calgary"),
        ("2021 — 2027", False, "Mount Royal University", "b. computer information systems · dean's honor roll"),
    ]
    inventory = [
        ("01", "WEB &amp; INTERFACE", "TypeScript · React · Next.js · React Router · Astro · Vue · Three.js"),
        ("02", "SYSTEMS &amp; MOBILE", "Rust · Kotlin · Jetpack Compose · Electron · Arch · bwrap · uinput"),
        ("03", "BACKEND &amp; DATA", "Python · FastAPI · Node.js · Neon Postgres · SQLite · Payload · Typst"),
        ("04", "INFRA &amp; AI OPS", "Docker · Nginx · Playwright · GitHub Actions · MCP · Hermes"),
    ]

    tl_rows = []
    for i, (years, active, org, desc) in enumerate(timeline):
        y = 74 + i * 42
        dot = (
            f'<rect x="25" y="{y - 8}" width="6.5" height="6.5" fill="{t["accent"]}"/>'
            if active
            else f'<rect x="25.5" y="{y - 7.5}" width="5.5" height="5.5" fill="{t["bg"]}" stroke="{t["muted"]}" stroke-width="1"/>'
        )
        yr_color = t["accent"] if active else t["faint"]
        tl_rows.append(
            f'{dot}'
            f'<text x="44" y="{y - 1}" class="mono" font-size="9" font-weight="{"700" if active else "400"}" fill="{yr_color}">{years}</text>'
            f'<text x="122" y="{y - 1}" class="serif" font-size="13.8" font-weight="700" fill="{t["fg"]}">{org}</text>'
            f'<text x="44" y="{y + 14}" class="mono" font-size="9" fill="{t["muted"]}">{desc}</text>'
        )

    inv_rows = []
    for i, (num, label, items) in enumerate(inventory):
        y = 74 + i * 45
        inv_rows.append(
            f'<text x="454" y="{y - 1}" class="mono" font-size="9.5" font-weight="700" fill="{t["accent"]}">{num}</text>'
            f'<text x="476" y="{y - 1}" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t["fg"]}">{label}</text>'
            f'<text x="476" y="{y + 15}" class="mono" font-size="8.9" fill="{t["muted"]}">{items}</text>'
        )
        if i < len(inventory) - 1:
            inv_rows.append(
                f'<line x1="454" y1="{y + 26}" x2="856" y2="{y + 26}" stroke="{t["border"]}" stroke-width="0.8"/>'
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Experience chronology and technical inventory">
  <style>
    .serif {{ font-family: {SERIF}; }}
    .mono {{ font-family: {MONO}; font-variant-numeric: tabular-nums; }}
  </style>

  <!-- Base sheet -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <!-- Heavy top rule (portfolio-ii .section-heading grammar) -->
  <line x1="0" y1="1" x2="{w}" y2="1" stroke="{t['fg']}" stroke-width="1.5"/>

  <!-- Section header bar -->
  <text x="24" y="29" class="mono" font-size="10.5" font-weight="700" letter-spacing="1.3" fill="{t['accent']}">02</text>
  <text x="48" y="29" class="mono" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{t['fg']}">CHRONOLOGY &amp; TECHNICAL INVENTORY</text>
  <text x="856" y="29" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1" fill="{t['faint']}">FIG. 02  ·  SPECS NOT PILLS</text>
  <line x1="1" y1="42" x2="{w - 1}" y2="42" stroke="{t['border']}" stroke-width="1"/>

  <!-- Vertical column divider -->
  <line x1="432" y1="42" x2="432" y2="{h - 1}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Timeline rail -->
  <line x1="28.25" y1="68" x2="28.25" y2="246" stroke="{t['border']}" stroke-width="1"/>
  {''.join(tl_rows)}

  <!-- Right column inventory -->
  {''.join(inv_rows)}

  <!-- Desk hardware micro-footer in right column -->
  <line x1="454" y1="248" x2="856" y2="248" stroke="{t['border']}" stroke-width="0.9" stroke-dasharray="2 3"/>
  <rect x="454" y="263" width="5.5" height="5.5" fill="{t['accent']}"/>
  <text x="466" y="269" class="mono" font-size="9" letter-spacing="0.8" fill="{t['fg']}">DESK</text>
  <text x="504" y="269" class="mono" font-size="9" fill="{t['muted']}">CRUA 49" + 34" · REALFORCE R2TLA · G13 · Arch + Niri</text>
</svg>'''


def build_footer(t: dict[str, str], mode: str) -> str:
    w, h = 880, 58
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Brian Nguyen colophon">
  <style>
    .serif {{ font-family: {SERIF}; }}
    .mono {{ font-family: {MONO}; font-variant-numeric: tabular-nums; }}
  </style>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <line x1="0" y1="1" x2="{w}" y2="1" stroke="{t['fg']}" stroke-width="1.5"/>

  {reg_cross(24, 30, 5, t['accent'])}
  <text x="40" y="34" class="serif" font-size="14" font-weight="700" fill="{t['fg']}">brian<tspan fill="{t['accent']}" font-size="12" dy="-1" dx="-1">・</tspan><tspan dy="1" dx="-1">nguyen</tspan></text>
  <text x="160" y="33.5" class="mono" font-size="9.5" fill="{t['faint']}">/  telga</text>

  <text x="440" y="33.5" text-anchor="middle" class="serif" font-size="12.5" font-style="italic" fill="{t['muted']}">idk if i shoulda made this</text>

  <text x="844" y="33.5" text-anchor="end" class="mono" font-size="9.5" letter-spacing="0.8" fill="{t['faint']}">EN / 日本語  ·  51.05°N 114.07°W</text>
  <rect x="854" y="27" width="6" height="6" fill="{t['accent']}"/>
</svg>'''


def build_nav_chip(t: dict[str, str], label: str, width: int) -> str:
    h = 30
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {h}" width="{width}" height="{h}" role="img" aria-label="{label}">
  <style>
    .mono {{ font-family: {MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="0.5" y="0.5" width="2.5" height="{h - 1}" fill="{t['accent']}"/>
  <text x="{width / 2 + 1.5:.1f}" y="18.5" text-anchor="middle" class="mono" font-size="10.5" fill="{t['fg']}">{label} <tspan fill="{t['accent']}" font-weight="700">↗</tspan></text>
</svg>'''


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    generated = []

    for mode, theme in THEMES.items():
        plates = {
            f"hero-{mode}.svg": build_hero(theme, mode),
            f"work-kufuu-{mode}.svg": work_plate_shell(
                theme,
                mode,
                "01",
                "FOUNDER · ACTIVE",
                "Kufuu Consulting",
                "custom software, workflow automation &amp; self-hosted ops.",
                "REACT ROUTER 8 · FASTAPI · TYPST · DOCUMENSO · MCP",
                diagram_kufuu(theme),
                "Kufuu Consulting — custom software and workflow automation practice",
            ),
            f"work-loki-{mode}.svg": work_plate_shell(
                theme,
                mode,
                "02",
                "R&amp;D · ACTIVE",
                "LOKI Agent Workspace",
                "voice-first multi-agent desktop, fold deck &amp; gestures.",
                "ELECTRON · RUST VULKAN · BWRAP · HERMES · TLS",
                diagram_loki(theme),
                "LOKI — voice-first multi-agent desktop workspace and fold remote deck",
            ),
            f"work-portfolio-{mode}.svg": work_plate_shell(
                theme,
                mode,
                "03",
                "LIVE · ED. II",
                "Portfolio II &amp; Brian・OS",
                "bilingual EN/JA site, 3D desk, /now graph &amp; desktop.",
                "ASTRO · REACT · THREE.JS · NEON · briangn.runs-on.dev",
                diagram_portfolio(theme),
                "Portfolio II and BrianOS — personal website and windowed desktop",
            ),
            f"work-fold-{mode}.svg": work_plate_shell(
                theme,
                mode,
                "04",
                "SYSTEMS · CLIENT",
                "FoldKBM &amp; Client Platforms",
                "rootless Android uinput controller + multi-site CMS.",
                "KOTLIN · SHIZUKU · NEXT.JS · PAYLOAD CMS 3 · NEON",
                diagram_fold_client(theme),
                "FoldKBM Android input surface and multi-location client platforms",
            ),
            f"ledger-{mode}.svg": build_ledger(theme, mode),
            f"footer-{mode}.svg": build_footer(theme, mode),
            f"nav-portfolio-{mode}.svg": build_nav_chip(theme, "portfolio", 114),
            f"nav-kufuu-{mode}.svg": build_nav_chip(theme, "kufuu.ca", 108),
            f"nav-os-{mode}.svg": build_nav_chip(theme, "brian・os", 118),
            f"nav-now-{mode}.svg": build_nav_chip(theme, "/now", 84),
            f"nav-loki-{mode}.svg": build_nav_chip(theme, "lab/loki", 108),
            f"nav-email-{mode}.svg": build_nav_chip(theme, "brian@kufuu.ca", 160),
        }

        for filename, content in plates.items():
            ET.fromstring(content)  # self-check: valid XML
            path = OUT_DIR / filename
            path.write_text(content, encoding="utf-8")
            generated.append(path)

    print(f"Generated and validated {len(generated)} SVG assets in {OUT_DIR}")


if __name__ == "__main__":
    main()
