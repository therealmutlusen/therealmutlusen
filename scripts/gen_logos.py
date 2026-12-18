"""Builds the project logo tiles in assets/logos/.

Usage: python3 scripts/gen_logos.py <folder with source PNG/SVG files> assets/logos

Source files (from each project's own repo, resized to 160 px with sips):
  uniss-160.png, smokeinsight-160.png, mythoscan-160.png, mylib-160.png, tbh.svg
"""
import base64, sys, pathlib

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
EDGE = """<linearGradient id="edge" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0" stop-color="#ff2e7e"/><stop offset=".5" stop-color="#7a5cff"/><stop offset="1" stop-color="#19d3ff"/>
    </linearGradient>"""


def tile(name, label, data_uri, bg, pad):
    size = 112 - 2 * pad
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="112" height="112" viewBox="0 0 112 112" role="img" aria-label="{label}">
  <defs><clipPath id="c"><rect width="112" height="112" rx="26"/></clipPath></defs>
  <g clip-path="url(#c)">
    <rect width="112" height="112" fill="{bg}"/>
    <image href="{data_uri}" x="{pad}" y="{pad}" width="{size}" height="{size}"/>
  </g>
  <rect x=".75" y=".75" width="110.5" height="110.5" rx="25.5" fill="none" stroke="#8aa3ae" stroke-opacity=".35" stroke-width="1.5"/>
</svg>
"""
    (out / f"{name}.svg").write_text(svg, encoding="utf-8")


def png(name):
    return "data:image/png;base64," + base64.b64encode((src / name).read_bytes()).decode()


def svg_uri(name):
    return "data:image/svg+xml;base64," + base64.b64encode((src / name).read_bytes()).decode()


tile("uniss", "UniSS logo", png("uniss-160.png"), "#ffffff", 22)
tile("mylib", "myLib logo", png("mylib-160.png"), "#ffffff", 14)
tile("mythoscan", "MythoScan logo", png("mythoscan-160.png"), "#1a73e8", 0)
tile("smokeinsight", "SmokeInsight logo", png("smokeinsight-160.png"), "#f4f6f6", 0)
tile("tbh-viewer", "TBH Viewer logo", svg_uri("tbh.svg"), "#0f1218", 0)

# Initials badge (no logo file exists for this project)
(out / "yonetim-kampus.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="112" height="112" viewBox="0 0 112 112" role="img" aria-label="Yönetim Kampüs">
  <defs>{EDGE}</defs>
  <rect width="112" height="112" rx="26" fill="#0b1a24"/>
  <rect x="1" y="1" width="110" height="110" rx="25" fill="none" stroke="url(#edge)" stroke-width="2"/>
  <text x="56" y="69" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="url(#edge)">YK</text>
</svg>
""", encoding="utf-8")

# Animated "Private" lock badge
(out / "private.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="112" height="112" viewBox="0 0 112 112" role="img" aria-label="Private project">
  <defs>
    {EDGE}
    <clipPath id="c"><rect width="112" height="112" rx="26"/></clipPath>
    <linearGradient id="scan" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0" stop-color="#19d3ff" stop-opacity="0"/>
      <stop offset=".85" stop-color="#19d3ff" stop-opacity=".35"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity=".9"/>
    </linearGradient>
    <pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".9" fill="#2a4a5c"/></pattern>
    <style>
      .scan {{ animation: scan 2.8s cubic-bezier(.65,0,.35,1) infinite; }}
      @keyframes scan {{ from {{ transform: translateY(-40px); }} to {{ transform: translateY(112px); }} }}
      .ring {{ transform-box: fill-box; transform-origin: center; animation: ring 2.8s ease-out infinite; }}
      @keyframes ring {{ from {{ transform: scale(.7); opacity: .9; }} to {{ transform: scale(1.5); opacity: 0; }} }}
      .shackle {{ animation: lock 2.8s ease-in-out infinite; }}
      @keyframes lock {{ 0%, 70%, 100% {{ transform: translateY(0); }} 80% {{ transform: translateY(-4px); }} 88% {{ transform: translateY(0); }} }}
      .glow {{ animation: glow 2.8s ease-in-out infinite; }}
      @keyframes glow {{ 0%, 100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
      .shine {{ animation: shine 2.8s ease-in-out infinite; }}
      @keyframes shine {{ 0%, 35% {{ transform: translateX(-60px); }} 75%, 100% {{ transform: translateX(80px); }} }}
      .word {{ animation: word 2.8s ease-in-out infinite; }}
      @keyframes word {{ 0%, 100% {{ opacity: .8; }} 50% {{ opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{
        .scan, .ring, .shine {{ display: none; }}
        .word {{ animation: none; }}
        .shackle, .glow {{ animation: none; }}
      }}
    </style>
  </defs>
  <g clip-path="url(#c)">
    <rect width="112" height="112" fill="#08131b"/>
    <rect width="112" height="112" fill="url(#dots)"/>
    <circle class="ring" cx="56" cy="46" r="24" fill="none" stroke="url(#edge)" stroke-width="2"/>
    <rect class="scan" x="0" y="0" width="112" height="40" fill="url(#scan)"/>
  </g>
  <rect x="1" y="1" width="110" height="110" rx="25" fill="none" stroke="url(#edge)" stroke-width="2"/>
  <path class="shackle" d="M45 46 v-8 a11 11 0 0 1 22 0 v8" fill="none" stroke="#eef7fb" stroke-width="5" stroke-linecap="round"/>
  <rect class="glow" x="39" y="44" width="34" height="26" rx="7" fill="url(#edge)"/>
  <circle cx="56" cy="55" r="3.5" fill="#08131b"/><rect x="54.5" y="56" width="3" height="7" rx="1.5" fill="#08131b"/>
  <clipPath id="wordclip"><text x="56" y="92" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="800" letter-spacing="1">Private</text></clipPath>
  <text class="word" x="56" y="92" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="800" letter-spacing="1" fill="url(#edge)">Private</text>
  <g clip-path="url(#wordclip)"><g transform="translate(56 0) skewX(-20) translate(-56 0)"><rect class="shine" x="36" y="76" width="22" height="22" fill="#ffffff" opacity=".9"/></g></g>
</svg>
""", encoding="utf-8")
# Tall canvas: the tile sits at the top, the rest is transparent. In the README the
# image floats left at 56x112, so up to four text lines stay beside the logo.
for f in out.glob("*.svg"):
    if f.name == "private.svg":  # private rows have two lines, so this badge stays square
        continue
    t = f.read_text(encoding="utf-8")
    f.write_text(t.replace('width="112" height="112" viewBox="0 0 112 112"', 'width="112" height="224" viewBox="0 0 112 224"', 1), encoding="utf-8")
print("ok")
