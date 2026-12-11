"""The main street at dusk, drawn as SVG.

One scene, used three ways: inline in the scroll story, rendered to the hero
poster images, and rendered to a stand-in loop until the Veo 3 clips exist.
Shop windows are two layers (dark + warm). CSS fades the warm layer in when
the shop gets the `lit` class.
"""
import random

SHOPS = [
    # key, x, top, facade, fascia, label
    ("web",        80, 430, "#1B2C55", "#24407A", "Website"),
    ("google",    450, 470, "#35202C", "#6A2E3E", "Google"),
    ("reception", 820, 410, "#1D3532", "#27554F", "Reception"),
    ("apps",     1190, 450, "#383122", "#6E5A25", "Apps"),
]
W = 340          # shop width
BASE = 740       # pavement line


def _motif(key, x):
    """Dark silhouette sitting in the lit shop window (x = shop left)."""
    cx, cy = x + 115, 640
    if key == "web":      # browser window
        return (f'<g fill="#0A1A3A"><rect x="{cx-62}" y="{cy-44}" width="124" height="88" rx="6"/>'
                f'<rect x="{cx-52}" y="{cy-26}" width="104" height="60" rx="3" fill="#F6D98A"/>'
                f'<rect x="{cx-44}" y="{cy-18}" width="60" height="8" fill="#0A1A3A"/>'
                f'<rect x="{cx-44}" y="{cy-2}" width="88" height="5" fill="#0A1A3A" opacity=".6"/>'
                f'<rect x="{cx-44}" y="{cy+10}" width="70" height="5" fill="#0A1A3A" opacity=".6"/></g>')
    if key == "google":   # map pin
        return (f'<g fill="#0A1A3A"><path d="M{cx} {cy+52} C{cx-52} {cy+2} {cx-44} {cy-52} {cx} {cy-52} '
                f'C{cx+44} {cy-52} {cx+52} {cy+2} {cx} {cy+52}Z"/>'
                f'<circle cx="{cx}" cy="{cy-14}" r="17" fill="#F6D98A"/></g>')
    if key == "reception":  # speech bubble with three dots
        return (f'<g fill="#0A1A3A"><path d="M{cx-64} {cy-44} h128 a14 14 0 0 1 14 14 v58 a14 14 0 0 1 -14 14 '
                f'h-70 l-34 26 v-26 h-24 a14 14 0 0 1 -14 -14 v-58 a14 14 0 0 1 14 -14Z"/>'
                f'<circle cx="{cx-30}" cy="{cy}" r="8" fill="#F6D98A"/><circle cx="{cx}" cy="{cy}" r="8" fill="#F6D98A"/>'
                f'<circle cx="{cx+30}" cy="{cy}" r="8" fill="#F6D98A"/></g>')
    # apps: 2x2 grid of rounded squares
    s = 40
    return ('<g fill="#0A1A3A">' + "".join(
        f'<rect x="{cx-s-6+dx*(s+12)}" y="{cy-s-6+dy*(s+12)}" width="{s}" height="{s}" rx="9"/>'
        for dx in (0, 1) for dy in (0, 1)) + '</g>')


def _shop(i, key, x, top, facade, fascia, label):
    h = BASE - top
    chimney = f'<rect x="{x+250}" y="{top-46}" width="26" height="50" fill="#0B1733"/>' if i % 2 == 0 else ""
    # upper windows
    up = ""
    for ux in (x + 60, x + 210):
        up += (f'<rect x="{ux}" y="{top+34}" width="70" height="86" rx="3" fill="#0A1530"/>'
               f'<rect class="warm up" x="{ux}" y="{top+34}" width="70" height="86" rx="3" fill="url(#warm)"/>'
               f'<path d="M{ux+35} {top+34}v86M{ux} {top+77}h70" stroke="#0A1530" stroke-width="4" opacity=".7"/>')
    return f'''
<g class="shop" data-shop="{key}" id="shop-{key}">
  <ellipse class="glow" cx="{x+W/2}" cy="{BASE+90}" rx="230" ry="46" fill="url(#pool)"/>
  {chimney}
  <rect x="{x}" y="{top}" width="{W}" height="{h}" fill="{facade}"/>
  <rect x="{x}" y="{top}" width="{W}" height="10" fill="#0B1733" opacity=".55"/>
  {up}
  <rect x="{x-6}" y="470" width="{W+12}" height="64" fill="{fascia}"/>
  <rect x="{x-6}" y="530" width="{W+12}" height="6" fill="#0B1733" opacity=".5"/>
  <rect class="sign-lit" x="{x-6}" y="470" width="{W+12}" height="64" fill="url(#warm)"/>
  <text x="{x+W/2}" y="514" text-anchor="middle" class="fascia">{label}</text>
  <rect x="{x+28}" y="552" width="190" height="150" rx="4" fill="#0A1530"/>
  <rect class="warm win" x="{x+28}" y="552" width="190" height="150" rx="4" fill="url(#warm)"/>
  <g class="motif">{_motif(key, x)}</g>
  <path d="M{x+123} 552v150M{x+28} 627h190" stroke="#0A1530" stroke-width="5" opacity=".55"/>
  <rect x="{x+244}" y="552" width="62" height="188" rx="3" fill="#0A1530"/>
  <rect class="warm door" x="{x+244}" y="552" width="62" height="188" rx="3" fill="url(#warm)"/>
  <rect x="{x+22}" y="702" width="202" height="10" fill="#0B1733"/>
</g>'''


def _rain(uid, name, seed, n, length, period, opacity):
    """A strip `period` tall, drawn 5 times so a vertical slide of one period loops seamlessly."""
    rnd = random.Random(seed)
    lines = "".join(
        f'<line x1="{x}" y1="{y}" x2="{x-length*0.12:.0f}" y2="{y+length}"/>'
        for x, y in ((rnd.randint(-100, 1900), rnd.randint(0, period - length)) for _ in range(n)))
    uses = "".join(f'<use href="#{name}-{uid}" y="{k*period}"/>' for k in range(-1, 4))
    return (f'<defs><g id="{name}-{uid}" stroke="#BFD0F5" stroke-width="1.4" stroke-linecap="round">{lines}</g></defs>'
            f'<g class="rain {name}" opacity="{opacity}">{uses}</g>')


def _lamp(x):
    return f'''<g class="lamp"><rect x="{x-3}" y="520" width="6" height="{BASE-520}" fill="#0B1733"/>
  <rect x="{x-14}" y="506" width="28" height="22" rx="4" fill="#0B1733"/>
  <circle cx="{x}" cy="517" r="9" fill="#F2C75C"/>
  <circle cx="{x}" cy="517" r="70" fill="url(#lampglow)"/></g>'''


def scene(uid="s", rain=True):
    """Return the <svg> markup. `uid` keeps gradient ids unique per instance."""
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.randint(-200,1800)}" cy="{rnd.randint(-700,300)}" r="{rnd.choice([1,1,1.4])}" '
        f'opacity="{rnd.choice([.25,.4,.6])}"/>' for _ in range(110))
    shops = "".join(_shop(i, *s) for i, s in enumerate(SHOPS))
    lamps = "".join(_lamp(x) for x in (425, 795, 1165, 1535))
    # a church spire behind the street: a quiet Irish-town marker
    church = ('<g fill="#0B1733"><rect x="690" y="250" width="70" height="200"/>'
              '<polygon points="690,250 725,120 760,250"/><rect x="722" y="86" width="6" height="40"/>'
              '<rect x="708" y="98" width="34" height="6"/></g>')
    ridge = '<path d="M-800 470 L120 400 L360 430 L640 380 L1000 440 L1300 390 L1700 430 L2400 400 V760 H-800Z" fill="#0C1A3C"/>'
    rainlayers = (_rain(uid, "r1", 3, 70, 46, 450, .24) + _rain(uid, "r2", 9, 40, 70, 300, .16)) if rain else ""
    return f'''<svg class="street" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" role="img"
 aria-label="An Irish main street at dusk with four shops: Website, Google, Reception and Apps" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="sky-{uid}" gradientUnits="userSpaceOnUse" x1="0" y1="-100" x2="0" y2="740">
  <stop offset="0" stop-color="#050D20"/><stop offset=".5" stop-color="#0E2250"/>
  <stop offset=".8" stop-color="#2D3560"/><stop offset="1" stop-color="#7A5A58"/></linearGradient>
 <linearGradient id="warm" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#F8DE95"/><stop offset="1" stop-color="#E0A63A"/></linearGradient>
 <radialGradient id="pool"><stop offset="0" stop-color="#F2C75C" stop-opacity=".55"/><stop offset="1" stop-color="#F2C75C" stop-opacity="0"/></radialGradient>
 <radialGradient id="lampglow"><stop offset="0" stop-color="#F2C75C" stop-opacity=".35"/><stop offset="1" stop-color="#F2C75C" stop-opacity="0"/></radialGradient>
 <linearGradient id="road-{uid}" gradientUnits="userSpaceOnUse" x1="0" y1="740" x2="0" y2="1100"><stop offset="0" stop-color="#0D1A38"/><stop offset="1" stop-color="#060E22"/></linearGradient>
</defs>
<g class="world">
 <rect x="-800" y="-1600" width="3200" height="2400" fill="url(#sky-{uid})"/>
 <g fill="#DCE6FF">{stars}</g>
 {ridge}{church}
 {shops}
 {lamps}
 <rect x="-800" y="{BASE}" width="3200" height="600" fill="url(#road-{uid})"/>
 <rect x="-800" y="{BASE}" width="3200" height="8" fill="#16264D"/>
 <g stroke="#1B2F5C" stroke-width="2" opacity=".6"><path d="M-800 800H2400M-800 850H2400"/></g>
</g>
{rainlayers}
</svg>'''


if __name__ == "__main__":
    print(len(scene()))
