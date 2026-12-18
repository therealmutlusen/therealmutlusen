import sys, pathlib

out = pathlib.Path(sys.argv[1])

DIVIDER = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="12" viewBox="0 0 1200 12" role="img" aria-label="Section divider">
  <defs>
    <linearGradient id="g" x1="0" x2="1">
      <stop offset="0" stop-color="#ff2e7e" stop-opacity="0"/>
      <stop offset=".2" stop-color="#ff2e7e" stop-opacity=".55"/>
      <stop offset=".5" stop-color="#7a5cff" stop-opacity=".55"/>
      <stop offset=".8" stop-color="#19d3ff" stop-opacity=".55"/>
      <stop offset="1" stop-color="#19d3ff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="p">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".95"/>
      <stop offset=".35" stop-color="#ff2e7e" stop-opacity=".8"/>
      <stop offset="1" stop-color="#ff2e7e" stop-opacity="0"/>
    </radialGradient>
    <style>
      .pulse { animation: run 4.5s cubic-bezier(.65,0,.35,1) infinite; }
      @keyframes run { from { transform: translateX(-80px); } to { transform: translateX(1280px); } }
      @media (prefers-reduced-motion: reduce) { .pulse { display: none; } }
    </style>
  </defs>
  <rect y="5" width="1200" height="2" rx="1" fill="url(#g)"/>
  <ellipse class="pulse" cx="0" cy="6" rx="60" ry="6" fill="url(#p)"/>
</svg>
"""

# two sine-like waves drawn over 2400px so a -1200px loop is seamless
def wave(amp, base, phase):
    import math
    pts = []
    for x in range(0, 2401, 40):
        y = base + amp * math.sin((x / 1200) * 2 * math.pi * 2 + phase)
        pts.append(f"{x},{y:.1f}")
    return "M" + " L".join(pts) + " L2400,140 L0,140 Z"

FOOTER = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="140" viewBox="0 0 1200 140" role="img" aria-label="Decorative wave">
  <defs>
    <linearGradient id="w1" gradientUnits="userSpaceOnUse" x1="0" x2="600" spreadMethod="reflect"><stop offset="0" stop-color="#ff2e7e"/><stop offset=".5" stop-color="#7a5cff"/><stop offset="1" stop-color="#19d3ff"/></linearGradient>
    <linearGradient id="w2" gradientUnits="userSpaceOnUse" x1="0" x2="600" spreadMethod="reflect"><stop offset="0" stop-color="#19d3ff"/><stop offset=".5" stop-color="#ff2e7e"/><stop offset="1" stop-color="#7a5cff"/></linearGradient>
    <style>
      .a { animation: slide 14s linear infinite; }
      .b { animation: slide 22s linear infinite reverse; }
      @keyframes slide { from { transform: translateX(0); } to { transform: translateX(-1200px); } }
      @media (prefers-reduced-motion: reduce) { .a, .b { animation: none; } }
    </style>
  </defs>
  <path class="b" d="{W2}" fill="url(#w2)" opacity=".35"/>
  <path class="a" d="{W1}" fill="url(#w1)" opacity=".75"/>
</svg>
"""

(out / "divider.svg").write_text(DIVIDER, encoding="utf-8")
(out / "footer.svg").write_text(FOOTER.replace("{W1}", wave(14, 80, 0)).replace("{W2}", wave(18, 62, 1.6)), encoding="utf-8")
print("ok")
