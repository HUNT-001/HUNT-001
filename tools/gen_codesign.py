#!/usr/bin/env python3
"""assets/codesign-loop.svg — the model <-> machine co-design loop, mapped to real projects.
Same panel language as the other README SVGs (shell, palette, dot grid)."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
W, H = 1400, 500
CY, CY2, CY3, VI, AM = "#38BDF8", "#22D3EE", "#60A5FA", "#A78BFA", "#BC7B3A"
INK, DIM, TRACE, WELL = "#C8E0F8", "#7FA6D4", "#1B3566", "#0C1D3E"
MONO = "Consolas, 'JetBrains Mono', monospace"
SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

NODES = [  # kicker, title, sub1, sub2, accent
    ("01 · MODEL",    "Network",        "MobileViTv2-XS",       "BNN · CIFAR-10 79.29%", CY3),
    ("02 · NUMERICS", "Quantize",       "INT8 · XNOR-popcount", "Anvil: 2.7e8 configs",  VI),
    ("03 · MAPPING",  "Compile / map",  "Vitis AI · HLS",       "AMD Versal VCK190",     CY2),
    ("04 · SILICON",  "RTL",            "SystemVerilog",        "64x64 systolic array",  CY),
    ("05 · MEASURE",  "Profile",        "sub-100 ms (ViT)",     "374.5 GOP/s (BNN)",     AM),
]
BW, BH, GAP, X0, Y0 = 200, 124, 62, 76, 112
CYCLE = 7.5

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def build():
    xs = [X0 + i * (BW + GAP) for i in range(len(NODES))]
    ymid = Y0 + BH / 2
    out = []
    a = out.append

    # section label
    a(f'<text x="76" y="52" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{DIM}">CO-DESIGN LOOP</text>')
    a(f'<text x="76" y="82" font-family="{SANS}" font-size="22" font-weight="700" fill="{INK}">'
      f'The model and the machine are one design problem</text>')
    a(f'<text x="{W-76}" y="52" text-anchor="end" font-family="{MONO}" font-size="11" fill="#51607D">real projects, mapped to each stage</text>')

    # forward connectors
    for i in range(len(NODES) - 1):
        x1, x2 = xs[i] + BW, xs[i + 1]
        a(f'<line x1="{x1}" y1="{ymid}" x2="{x2-9}" y2="{ymid}" stroke="{TRACE}" stroke-width="2"/>')
        a(f'<line class="flow" x1="{x1}" y1="{ymid}" x2="{x2-9}" y2="{ymid}" stroke="{CY}" stroke-width="2" stroke-dasharray="5 7"/>')
        a(f'<path d="M{x2-10},{ymid-5} L{x2-1},{ymid} L{x2-10},{ymid+5} Z" fill="{CY}"/>')

    # feedback path (measure -> revise the model)
    xl, xr, yb = xs[0] + BW / 2, xs[-1] + BW / 2, Y0 + BH + 58
    fb = f"M{xr},{Y0+BH} V{yb} H{xl} V{Y0+BH+9}"
    a(f'<path d="{fb}" stroke="{TRACE}" stroke-width="2" fill="none" stroke-linejoin="round"/>')
    a(f'<path class="flowr" d="{fb}" stroke="{VI}" stroke-width="2" fill="none" stroke-dasharray="5 7" stroke-linejoin="round"/>')
    a(f'<path d="M{xl-5},{Y0+BH+10} L{xl},{Y0+BH+1} L{xl+5},{Y0+BH+10} Z" fill="{VI}"/>')
    a(f'<rect x="{(xl+xr)/2-240}" y="{yb-12}" width="480" height="24" rx="12" fill="#071226" stroke="{TRACE}"/>')
    a(f'<text x="{(xl+xr)/2}" y="{yb+4}" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{VI}">'
      f'measure  →  find the bottleneck  →  change the model or the hardware</text>')

    # nodes
    for i, (kick, title, s1, s2, col) in enumerate(NODES):
        x = xs[i]
        a(f'<rect class="node" style="animation-delay:{i*CYCLE/len(NODES):.2f}s" x="{x}" y="{Y0}" width="{BW}" height="{BH}" rx="14" fill="{WELL}" stroke="{TRACE}" stroke-width="1.4"/>')
        a(f'<rect x="{x}" y="{Y0}" width="{BW}" height="4" rx="2" fill="{col}" opacity="0.9"/>')
        a(f'<text x="{x+18}" y="{Y0+28}" font-family="{MONO}" font-size="10.5" letter-spacing="1.8" fill="{col}">{esc(kick)}</text>')
        a(f'<text x="{x+18}" y="{Y0+56}" font-family="{SANS}" font-size="19" font-weight="700" fill="{INK}">{esc(title)}</text>')
        a(f'<text x="{x+18}" y="{Y0+84}" font-family="{MONO}" font-size="11.5" fill="{DIM}">{esc(s1)}</text>')
        a(f'<text x="{x+18}" y="{Y0+103}" font-family="{MONO}" font-size="11.5" fill="{INK}">{esc(s2)}</text>')

    # travelling pulses
    fwd = f"M{xs[0]+BW},{ymid} H{xs[-1]}"
    a(f'<circle r="4.5" fill="#E0F2FE"><animateMotion dur="{CYCLE}s" repeatCount="indefinite" path="M{xs[0]+8},{ymid} H{xs[-1]+BW-8}"/>'
      f'<animate attributeName="opacity" values="0;1;1;0" dur="{CYCLE}s" repeatCount="indefinite"/></circle>')
    a(f'<circle r="4" fill="#EDE9FE"><animateMotion dur="{CYCLE}s" begin="{CYCLE/2}s" repeatCount="indefinite" path="{fb}"/>'
      f'<animate attributeName="opacity" values="0;1;1;0" dur="{CYCLE}s" begin="{CYCLE/2}s" repeatCount="indefinite"/></circle>')

    # insight cards
    cy0, ch, cw, cg = 322, 140, 396, 30
    cards = [
        ("MEMORY-BOUND, NOT COMPUTE-BOUND", CY,
         ["Most inference waits on bandwidth,", "not on arithmetic. Attainable speed is", "min(P_peak, I x B) on the roofline."], "roof"),
        ("QUANTIZATION IS A BANDWIDTH TRADE", VI,
         ["Fewer bits per weight means fewer bytes", "moved per token. A BNN turns multiply-", "accumulate into XNOR + popcount."], "bits"),
        ("A FAST ACCELERATOR MUST BE CORRECT", AM,
         ["Throughput means nothing if the output", "drifts from the software reference.", "I check RTL against that baseline."], "check"),
    ]
    for k, (head, col, lines, glyph) in enumerate(cards):
        cx = 76 + k * (cw + cg)
        a(f'<rect x="{cx}" y="{cy0}" width="{cw}" height="{ch}" rx="14" fill="#071226" stroke="{TRACE}"/>')
        a(f'<text x="{cx+22}" y="{cy0+32}" font-family="{MONO}" font-size="11" letter-spacing="1.6" fill="{col}">{head}</text>')
        for j, ln in enumerate(lines):
            a(f'<text x="{cx+22}" y="{cy0+64+j*22}" font-family="{SANS}" font-size="13.5" fill="{INK if j==0 else DIM}">{esc(ln)}</text>')
        gx, gy = cx + cw - 92, cy0 + 22
        if glyph == "roof":
            a(f'<polyline points="{gx},{gy+52} {gx+44},{gy+14} {gx+70},{gy+14}" stroke="{col}" stroke-width="2.2" fill="none" stroke-linejoin="round"/>')
            a(f'<circle cx="{gx+30}" cy="{gy+26}" r="4" fill="{col}"><animate attributeName="cx" values="{gx+12};{gx+44};{gx+12}" dur="4s" repeatCount="indefinite"/>'
              f'<animate attributeName="cy" values="{gy+42};{gy+14};{gy+42}" dur="4s" repeatCount="indefinite"/></circle>')
        elif glyph == "bits":
            for b in range(8):
                on = b in (1, 2, 5, 6)
                a(f'<rect x="{gx+b*9}" y="{gy+22}" width="7" height="22" rx="1.5" fill="{col if on else TRACE}">'
                  f'<animate attributeName="opacity" values="1;.35;1" dur="{2.2+b*0.15:.2f}s" repeatCount="indefinite"/></rect>')
        else:
            a(f'<circle cx="{gx+34}" cy="{gy+30}" r="22" stroke="{col}" stroke-width="2.2" fill="none"/>')
            a(f'<path d="M{gx+24},{gy+30} l8,8 l14,-16" stroke="{col}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

    style = f'''<style>
    .flow  {{ animation: flow 1.1s linear infinite; }}
    .flowr {{ animation: flow 1.1s linear infinite reverse; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -24; }} }}
    .node {{ animation: lit {CYCLE}s ease-in-out infinite; }}
    @keyframes lit {{ 0%, 24%, 100% {{ stroke: {TRACE}; }} 8%, 16% {{ stroke: {CY}; }} }}
  </style>'''

    body = "\n    ".join(out)
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <title>Co-design loop: model, quantization, mapping, RTL, measurement, and back</title>
  {style}
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#030811"/><stop offset="45%" stop-color="#071226"/><stop offset="100%" stop-color="#0C1D3E"/>
    </linearGradient>
    <radialGradient id="amb" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({W/2} {H/2}) scale({W*0.45} {H*0.7})">
      <stop offset="0%" stop-color="#1D4ED8" stop-opacity="0.17"/><stop offset="100%" stop-color="#1D4ED8" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="36" height="36" patternUnits="userSpaceOnUse"><circle cx="18" cy="18" r="0.7" fill="#4A90D9" fill-opacity="0.09"/></pattern>
    <clipPath id="clip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" rx="18" fill="url(#amb)"/>
  <g clip-path="url(#clip)">
    <rect width="{W}" height="{H}" fill="url(#dotGrid)"/>
    {body}
    <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17.5" fill="none" stroke="{TRACE}" opacity="0.7"/>
  </g>
</svg>
'''

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "codesign-loop.svg"), "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote codesign-loop.svg")
