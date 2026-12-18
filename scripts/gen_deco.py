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

import math

H = 180  # footer height

# Waves are drawn over 2400 px with a 600 px period, so a -1200 px slide loops seamlessly.
def pts(amp, base, phase):
    return [(x, base + amp * math.sin((x / 600) * 2 * math.pi + phase)) for x in range(0, 2401, 30)]

def line(amp, base, phase):
    return "M" + " L".join(f"{x},{y:.1f}" for x, y in pts(amp, base, phase))

def area(amp, base, phase):
    return line(amp, base, phase) + f" L2400,{H} L0,{H} Z"

def morph(fn, amp, base, phase):
    # breathe: the amplitude grows and shrinks, the crest shifts a little
    return ";".join([fn(amp, base, phase), fn(amp * 1.7, base - 6, phase + .5), fn(amp * .7, base + 4, phase - .3), fn(amp, base, phase)])

LAYERS = [  # class, amp, base, phase, gradient, opacity, morph seconds
    ("c", 16, 58, 2.4, "w3", ".25", "9s"),
    ("b", 18, 76, 1.6, "w2", ".45", "7s"),
    ("a", 14, 96, 0.0, "w1", ".9", "5.5s"),
]

def layer(cls, amp, base, phase, grad, op, dur, live):
    anim = f'<animate attributeName="d" dur="{dur}" repeatCount="indefinite" calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1" values="{morph(area, amp, base, phase)}"/>' if live else ""
    return f'<path class="{cls}" d="{area(amp, base, phase)}" fill="url(#{grad})" opacity="{op}">{anim}</path>'

def glow(live):
    cls, amp, base, phase, *_ , dur = LAYERS[2]
    anim = f'<animate attributeName="d" dur="{dur}" repeatCount="indefinite" calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1" values="{morph(line, amp, base, phase)}"/>' if live else ""
    return f'<path class="{cls}" d="{line(amp, base, phase)}" fill="none" stroke="url(#gl)" stroke-width="2.5" filter="url(#soft)">{anim}</path>'

def group(live):
    return "\n      ".join([layer(*l, live) for l in LAYERS] + [glow(live)])

FOOTER = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{H}" viewBox="0 0 1200 {H}" role="img" aria-label="Decorative wave">
  <defs>
    <linearGradient id="w1" gradientUnits="userSpaceOnUse" x1="0" x2="600" spreadMethod="reflect"><stop offset="0" stop-color="#ff2e7e"/><stop offset=".5" stop-color="#7a5cff"/><stop offset="1" stop-color="#19d3ff"/></linearGradient>
    <linearGradient id="w2" gradientUnits="userSpaceOnUse" x1="0" x2="600" spreadMethod="reflect"><stop offset="0" stop-color="#19d3ff"/><stop offset=".5" stop-color="#ff2e7e"/><stop offset="1" stop-color="#7a5cff"/></linearGradient>
    <linearGradient id="w3" gradientUnits="userSpaceOnUse" x1="0" x2="600" spreadMethod="reflect"><stop offset="0" stop-color="#7a5cff"/><stop offset=".5" stop-color="#19d3ff"/><stop offset="1" stop-color="#ff2e7e"/></linearGradient>
    <linearGradient id="gl" gradientUnits="userSpaceOnUse" x1="0" x2="600" spreadMethod="reflect"><stop offset="0" stop-color="#ffffff" stop-opacity=".2"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".95"/><stop offset="1" stop-color="#ffffff" stop-opacity=".2"/></linearGradient>
    <filter id="soft" x="-5%" y="-50%" width="110%" height="200%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <!-- fade the left, right and bottom edges into the page -->
    <linearGradient id="fx" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
    <linearGradient id="fy" x1="0" x2="0" y1="0" y2="1"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
    <mask id="mx" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="{H}"><rect width="1200" height="{H}" fill="url(#fx)"/></mask>
    <mask id="my" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="{H}"><rect width="1200" height="{H}" fill="url(#fy)"/></mask>
    <style>
      .a {{ animation: slide 12s linear infinite; }}
      .b {{ animation: slide 18s linear infinite reverse; }}
      .c {{ animation: slide 26s linear infinite; }}
      @keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1200px); }} }}
      .still {{ display: none; }}
      @media (prefers-reduced-motion: reduce) {{
        .live {{ display: none; }}
        .still {{ display: inline; }}
        .a, .b, .c {{ animation: none; }}
      }}
    </style>
  </defs>
  <g mask="url(#mx)">
    <g mask="url(#my)">
      <g class="live">
      {group(True)}
      </g>
      <g class="still">
      {group(False)}
      </g>
    </g>
  </g>
</svg>
"""

(out / "divider.svg").write_text(DIVIDER, encoding="utf-8")
(out / "footer.svg").write_text(FOOTER, encoding="utf-8")
print("ok")
