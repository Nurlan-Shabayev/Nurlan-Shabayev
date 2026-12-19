"""
Draws banner_dark.svg and banner_light.svg for the profile README.
Background: an hourly demand series (observed) followed by a model
forecast with a prediction interval, like the output of an ML pipeline.
Run:  python make_banner.py
"""
import numpy as np

W, H = 1000, 250
rng = np.random.default_rng(11)

# simulated hourly demand: daily cycle + weekly drift + noise
hours = np.arange(24 * 6)
base = 40 + 25 * np.sin((hours % 24 - 7) / 24 * 2 * np.pi).clip(min=-0.3) \
       + 12 * np.sin((hours % 24 - 16) / 24 * 4 * np.pi).clip(min=0)
y = base + rng.normal(0, 4, hours.size)
split = 24 * 4                      # last 2 days are "forecast"
fc = base[split:] + rng.normal(0, 1.2, hours.size - split)
band = np.linspace(5, 11, hours.size - split)

THEMES = {
    "dark": dict(bg1="#0d1117", bg2="#161b2e", grid="#222b3d", name="#e6edf3",
                 sub="#9fb3c8", tag="#6c8eb3", obs="#58a6ff", fc="#f0883e",
                 band="#f0883e", split="#3b4a63"),
    "light": dict(bg1="#f5f8fc", bg2="#e6eef8", grid="#d5e0ec", name="#0d1b2a",
                  sub="#33506e", tag="#5a7896", obs="#0969da", fc="#bc4c00",
                  band="#fb8f44", split="#b6c6d8"),
}

x0, x1, y0, y1 = 470, 975, 35, 215
ymin, ymax = y.min() - 8, y.max() + 12
sx = lambda i: x0 + (x1 - x0) * i / (hours.size - 1)
sy = lambda v: y1 - (y1 - y0) * (v - ymin) / (ymax - ymin)


def line(idx, vals):
    return " ".join(f"{'M' if k == 0 else 'L'}{sx(i):.1f},{sy(v):.1f}"
                    for k, (i, v) in enumerate(zip(idx, vals)))


for name, t in THEMES.items():
    parts = []
    for gx in np.linspace(x0, x1, 7):
        parts.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{y1}" stroke="{t["grid"]}"/>')
    for gy in np.linspace(y0, y1, 5):
        parts.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="{t["grid"]}"/>')
    fi = hours[split:]
    upper = " ".join(f"L{sx(i):.1f},{sy(v):.1f}" for i, v in zip(fi, fc + band))
    lower = " ".join(f"L{sx(i):.1f},{sy(v):.1f}" for i, v in zip(fi[::-1], (fc - band)[::-1]))
    parts.append(f'<path d="M{sx(fi[0]):.1f},{sy(fc[0] + band[0]):.1f} {upper} {lower} Z" '
                 f'fill="{t["band"]}" opacity="0.18"/>')
    sp = sx(split)
    parts.append(f'<line x1="{sp:.1f}" y1="{y0}" x2="{sp:.1f}" y2="{y1}" stroke="{t["split"]}" '
                 f'stroke-width="1.5" stroke-dasharray="4 4"/>')
    parts.append(f'<path d="{line(hours[:split + 1], y[:split + 1])}" fill="none" '
                 f'stroke="{t["obs"]}" stroke-width="1.8"/>')
    parts.append(f'<path d="{line(fi, fc)}" fill="none" stroke="{t["fc"]}" '
                 f'stroke-width="2.2" stroke-dasharray="7 4"/>')
    parts.append(f'<text x="{sp - 8:.1f}" y="{y0 + 14}" font-size="11" text-anchor="end" '
                 f'fill="{t["tag"]}" font-family="Consolas, monospace">observed</text>')
    parts.append(f'<text x="{sp + 8:.1f}" y="{y0 + 14}" font-size="11" '
                 f'fill="{t["tag"]}" font-family="Consolas, monospace">forecast</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t["bg1"]}" stop-opacity="1"/>
    <stop offset="0.45" stop-color="{t["bg1"]}" stop-opacity="0.85"/>
    <stop offset="0.58" stop-color="{t["bg1"]}" stop-opacity="0"/>
  </linearGradient>
</defs>
<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/>
{chr(10).join(parts)}
<rect width="{W}" height="{H}" rx="14" fill="url(#fade)"/>
<g font-family="'Segoe UI', Helvetica, Arial, sans-serif">
  <text x="44" y="104" font-size="44" font-weight="700" fill="{t["name"]}">Nurlan Shabayev</text>
  <text x="46" y="142" font-size="21" fill="{t["sub"]}">Data &amp; ML Engineer</text>
  <text x="46" y="186" font-size="15" fill="{t["tag"]}">ML pipelines · forecasting · statistical modelling</text>
  <text x="46" y="208" font-size="15" fill="{t["tag"]}">Python · SQL · R</text>
</g>
</svg>
'''
    with open(f"banner_{name}.svg", "w", encoding="utf-8") as f:
        f.write(svg)
print("Wrote banner_dark.svg and banner_light.svg")
