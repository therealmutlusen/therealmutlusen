import sys, pathlib

out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": dict(bg="#050d14", ink="#eef7fb", mute="#9cb8c4", hot="#ff2e7e", cy="#19d3ff", vi="#7a5cff",
                 glass="#ffffff", glass_op=".06", stroke_op=".22", blob_op=".55", grain_op=".11", dot="#24465a",
                 blend="screen", ab_op=".85"),
    "light": dict(bg="#f4f9fc", ink="#06222e", mute="#3d5f6c", hot="#ff2e7e", cy="#00b4e0", vi="#7a5cff",
                  glass="#ffffff", glass_op=".55", stroke_op=".9", blob_op=".32", grain_op=".07", dot="#c4dce6",
                  blend="multiply", ab_op=".55"),
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

TPL = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-labelledby="t d">
  <title id="t">Mutlu Şen</title>
  <desc id="d">Full-stack developer. .NET, React, React Native. Web, mobile and TV apps.</desc>
  <defs>
    <clipPath id="card"><rect width="1200" height="300" rx="20"/></clipPath>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3" stitchTiles="stitch" result="n">
        <animate attributeName="seed" values="1;2;3;4;5;6;7;8" dur=".8s" calcMode="discrete" repeatCount="indefinite"/>
      </feTurbulence>
      <feColorMatrix in="n" type="matrix" values="1.6 0 0 0 -.3  0 1.6 0 0 -.3  0 0 1.6 0 -.3  0 0 0 0 1"/>
    </filter>
    <filter id="grainStatic" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3" stitchTiles="stitch" result="n"/>
      <feColorMatrix in="n" type="matrix" values="1.6 0 0 0 -.3  0 1.6 0 0 -.3  0 0 1.6 0 -.3  0 0 0 0 1"/>
    </filter>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{dot}"/></pattern>
    <linearGradient id="edge" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0" stop-color="{hot}"/><stop offset=".5" stop-color="{vi}"/><stop offset="1" stop-color="{cy}"/>
    </linearGradient>
    <linearGradient id="sh" x1="0" x2="1">
      <stop offset="0" stop-color="{glass}" stop-opacity="0"/><stop offset=".5" stop-color="{glass}" stop-opacity=".14"/><stop offset="1" stop-color="{glass}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .t {{ font-family: {font}; }}
      .glass {{ fill: {glass}; fill-opacity: {glass_op}; stroke: url(#edge); stroke-opacity: {stroke_op}; stroke-width: 1.5; }}
      .b1, .b2, .b3 {{ transform-box: fill-box; transform-origin: center; }}
      .b1 {{ animation: d1 18s ease-in-out infinite alternate; }}
      .b2 {{ animation: d2 22s ease-in-out infinite alternate; }}
      .b3 {{ animation: d3 26s ease-in-out infinite alternate; }}
      @keyframes d1 {{ to {{ transform: translate(180px, 60px) scale(1.25); }} }}
      @keyframes d2 {{ to {{ transform: translate(-220px, -40px) scale(.85); }} }}
      @keyframes d3 {{ to {{ transform: translate(-120px, 70px) scale(1.2); }} }}
      .ab {{ mix-blend-mode: {blend}; opacity: {ab_op}; }}
      .abr {{ animation: gr 7s steps(1) 2s infinite; transform: translate(-2px, 0); }}
      .abc {{ animation: gc 7s steps(1) 2s infinite; transform: translate(2px, 0); }}
      @keyframes gr {{ 0%, 88%, 100% {{ transform: translate(-2px, 0); }} 90% {{ transform: translate(-9px, 1px); }} 92% {{ transform: translate(5px, -2px); }} 94% {{ transform: translate(-4px, 0); }} }}
      @keyframes gc {{ 0%, 88%, 100% {{ transform: translate(2px, 0); }} 90% {{ transform: translate(9px, -1px); }} 92% {{ transform: translate(-6px, 2px); }} 94% {{ transform: translate(4px, 0); }} }}
      .slice {{ opacity: 0; animation: sl 7s steps(1) 2s infinite; }}
      @keyframes sl {{ 0%, 89%, 95%, 100% {{ opacity: 0; transform: none; }} 90% {{ opacity: 1; transform: translateX(14px); }} 92% {{ opacity: 1; transform: translateX(-10px); }} }}
      .in {{ animation: rise .9s cubic-bezier(.2,.8,.2,1) both; }}
      .d1 {{ animation-delay: .1s; }} .d3 {{ animation-delay: 1.5s; }} .d4 {{ animation-delay: .5s; }} .d5 {{ animation-delay: .7s; }} .d6 {{ animation-delay: .9s; }}
      @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); filter: blur(6px); }} to {{ opacity: 1; transform: none; filter: none; }} }}
      .bar {{ transform-box: fill-box; transform-origin: 50% 100%; animation: grow .8s cubic-bezier(.2,.8,.2,1) both; }}
      @keyframes grow {{ from {{ transform: scaleY(0); }} to {{ transform: scaleY(1); }} }}
      .type {{ opacity: 0; animation: type 1.1s steps(20) .45s both; }}
      @keyframes type {{ 0% {{ opacity: 1; transform: none; }} 99% {{ opacity: 1; transform: translateX(300px); }} 100% {{ opacity: 0; transform: translateX(300px); }} }}
      .float {{ animation: float 6s ease-in-out infinite; }}
      .f2 {{ animation-delay: -2s; }} .f3 {{ animation-delay: -4s; }}
      @keyframes float {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
      .sheen {{ animation: sheen 8s ease-in-out 1.6s infinite both; }}
      @keyframes sheen {{ 0% {{ transform: translateX(-300px); }} 55%, 100% {{ transform: translateX(1300px); }} }}
      .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
      @keyframes pulse {{ 0%, 100% {{ opacity: .45; }} 50% {{ opacity: 1; }} }}
      .cur {{ animation: blink 1.1s steps(1) infinite; }}
      @keyframes blink {{ 50% {{ opacity: 0; }} }}
      .gs {{ display: none; }}
      @media (prefers-reduced-motion: reduce) {{
        .b1, .b2, .b3, .abr, .abc, .in, .bar, .type, .float, .pulse, .cur {{ animation: none; }}
        .slice, .sheen, .ga {{ display: none; }}
        .gs {{ display: inline; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#card)">
    <rect width="1200" height="300" fill="{bg}"/>
    <!-- aurora -->
    <g filter="url(#blur)" opacity="{blob_op}">
      <circle class="b1" cx="760" cy="40" r="150" fill="{hot}"/>
      <circle class="b2" cx="1080" cy="250" r="170" fill="{cy}"/>
      <circle class="b3" cx="900" cy="200" r="120" fill="{vi}"/>
    </g>
    <rect x="560" width="640" height="300" fill="url(#dots)" opacity=".7"/>
    <!-- chromatic grain -->
    <rect class="ga" width="1200" height="300" filter="url(#grain)" opacity="{grain_op}" style="mix-blend-mode: overlay"/>
    <rect class="gs" width="1200" height="300" filter="url(#grainStatic)" opacity="{grain_op}" style="mix-blend-mode: overlay"/>
    <rect class="sheen" x="0" width="240" height="300" fill="url(#sh)"/>
  </g>
  <rect x="1" y="1" width="1198" height="298" rx="19" fill="none" stroke="url(#edge)" stroke-opacity=".5" stroke-width="2"/>

  <!-- name with chromatic aberration -->
  <rect class="bar" x="64" y="86" width="8" height="128" rx="4" fill="url(#edge)"/>
  <g class="in d1">
    <text class="t ab abr" x="96" y="140" font-size="64" font-weight="800" fill="{hot}">Mutlu Şen</text>
    <text class="t ab abc" x="96" y="140" font-size="64" font-weight="800" fill="{cy}">Mutlu Şen</text>
    <text class="t" x="96" y="140" font-size="64" font-weight="800" fill="{ink}">Mutlu Şen</text>
    <svg class="slice" x="0" y="112" width="600" height="14" viewBox="0 112 600 14" overflow="hidden">
      <text class="t" x="96" y="140" font-size="64" font-weight="800" fill="{cy}">Mutlu Şen</text>
    </svg>
  </g>
  <text class="t" x="98" y="184" font-size="26" font-weight="600" fill="{ink}">Full-stack developer<tspan class="cur" fill="{hot}">_</tspan></text>
  <rect class="type" x="96" y="160" width="300" height="34" fill="{bg}"/>
  <text class="t in d3" x="98" y="216" font-size="20" fill="{mute}">.NET · React · React Native</text>

  <!-- devices -->
  <g transform="translate(612 92)"><g class="in d4"><g class="float">
    <rect class="glass" width="66" height="128" rx="12"/>
    <rect x="23" y="8" width="20" height="5" rx="2.5" fill="{mute}" opacity=".5"/>
    <rect x="10" y="24" width="46" height="46" rx="8" fill="url(#edge)"/>
    <rect x="10" y="80" width="46" height="7" rx="3.5" fill="{mute}" opacity=".6"/>
    <rect x="10" y="94" width="32" height="7" rx="3.5" fill="{mute}" opacity=".6"/>
    <text class="t" x="33" y="160" font-size="15" text-anchor="middle" fill="{mute}">mobile</text>
  </g></g></g>
  <g transform="translate(700 70)"><g class="in d5"><g class="float f2">
    <rect class="glass" width="250" height="160" rx="12"/>
    <circle cx="18" cy="14" r="5" fill="{hot}"/><circle cx="36" cy="14" r="5" fill="{mute}" opacity=".6"/><circle cx="54" cy="14" r="5" fill="{mute}" opacity=".6"/>
    <rect x="20" y="48" width="140" height="12" rx="6" fill="{ink}" opacity=".85"/>
    <rect x="20" y="72" width="200" height="8" rx="4" fill="{mute}" opacity=".6"/>
    <rect x="20" y="90" width="170" height="8" rx="4" fill="{mute}" opacity=".6"/>
    <rect x="20" y="118" width="80" height="24" rx="12" fill="url(#edge)"/>
    <text class="t" x="125" y="182" font-size="15" text-anchor="middle" fill="{mute}">web</text>
  </g></g></g>
  <g transform="translate(975 92)"><g class="in d6"><g class="float f3">
    <rect class="glass" width="170" height="104" rx="10"/>
    <rect x="12" y="12" width="44" height="60" rx="6" fill="{mute}" opacity=".35"/>
    <rect x="63" y="12" width="44" height="60" rx="6" fill="{mute}" opacity=".35"/>
    <rect class="pulse" x="114" y="12" width="44" height="60" rx="6" fill="url(#edge)"/>
    <rect x="12" y="82" width="90" height="8" rx="4" fill="{mute}" opacity=".6"/>
    <rect x="60" y="104" width="50" height="8" rx="2" fill="{mute}" opacity=".5"/>
    <text class="t" x="85" y="138" font-size="15" text-anchor="middle" fill="{mute}">tv</text>
  </g></g></g>
</svg>
"""

for name, c in THEMES.items():
    (out / f"header-{name}.svg").write_text(TPL.format(font=FONT, **c), encoding="utf-8")
print("ok")
