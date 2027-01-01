"""Draw the profile banner from the contribution calendar.

Needs GITHUB_TOKEN. Writes banner-dark.svg and banner-light.svg.
"""
import datetime
import json
import math
import os
import pathlib
import urllib.request

from character import CHARACTER, PLACE, SCARF, STYLE

LOGIN = "kankunnawat"
OUT = pathlib.Path(__file__).parent.parent
W, H, PITCH, CELL, LEFT, BASE = 860, 320, 15, 12, 27, 296
HOP, REST, ARC = 1.0, 12, 30  # seconds per hop, seconds stood at today, hop height
MAX_LIFT = 40  # he clears the title even when he hops from the highest point
THEMES = {
    "dark": dict(ramp=["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
                 ink="#f0f6fc", sub="#9198a1", outline="#f0f6fc"),
    "light": dict(ramp=["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
                  ink="#1f2328", sub="#59636e", outline="#ffffff"),
}

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar {
  totalContributions weeks { contributionDays { date weekday contributionCount } } } } } }"""


def fetch_calendar():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


cal = fetch_calendar()
weeks = [w["contributionDays"] for w in cal["weeks"]]
active = sorted(d["contributionCount"] for w in weeks for d in w if d["contributionCount"])
cuts = [active[int(len(active) * q)] for q in (0.25, 0.5, 0.75)] if active else []


def level(n):
    return 0 if n == 0 else 1 + sum(n > c for c in cuts)


# Average each week with its neighbours so the hill is smooth.
totals = [math.sqrt(sum(d["contributionCount"] for d in w)) for w in weeks]
smooth = []
for i in range(len(totals)):
    near = totals[max(0, i - 2): i + 3]
    smooth.append(sum(near) / len(near))
lift = [MAX_LIFT * s / (max(smooth) or 1) for s in smooth]
last = len(weeks) - 1
tops = [BASE - 7 * PITCH - h for h in lift]

# The first full week of each month gets a label, and he lands on each one, then on today.
labels, seen = [], None
for i, days in enumerate(weeks):
    first = datetime.date.fromisoformat(days[0]["date"])
    if first.month != seen and first.day <= 7:
        labels.append((i, f"{first:%b}"))
    seen = first.month
stones = [i for i, _ in labels if i < last] + [last]
JUMPING = (len(stones) - 1) * HOP
SHADES_ON = min(7, len(stones) - 1) * HOP - 0.2  # he lands on the 8th month
LOOP = JUMPING + REST
TAKEOFF, LAND = 0.25, 0.8  # shares of one hop


def spot(i):
    return LEFT + i * PITCH + CELL / 2, tops[i]


def timeline():
    """Keyframes for the hop path, the squash and stretch, and the feet."""
    def at(seconds):
        return f"{seconds / LOOP * 100:.2f}%"

    path, squash, kick = [], [], []
    for k, (a, b) in enumerate(zip(stones, stones[1:])):
        (x0, y0), (x1, y1), t0 = spot(a), spot(b), k * HOP
        path.append(f"{at(t0)}{{transform:translate({x0:.1f}px,{y0:.1f}px)}}")
        for n in range(9):
            u = n / 8
            x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - ARC * 4 * u * (1 - u)
            path.append(f"{at(t0 + (TAKEOFF + (LAND - TAKEOFF) * u) * HOP)}{{transform:translate({x:.1f}px,{y:.1f}px)}}")
        for share, sx, sy in ((0, 1, 1), (.17, 1.1, .84), (.32, .93, 1.1), (.55, 1, 1), (.78, .95, 1.06), (.86, 1.14, .8)):
            squash.append(f"{at(t0 + share * HOP)}{{transform:scale({sx},{sy})}}")
        kick.append(f"{at(t0 + TAKEOFF * HOP)},{at(t0 + LAND * HOP)}{{transform:none}}")
        kick.append(f"{at(t0 + .52 * HOP)}{{transform:translate(var(--kick),-8px) rotate(var(--turn))}}")
    x, y = spot(last)
    path.append(f"{at(JUMPING)},100%{{transform:translate({x:.1f}px,{y:.1f}px)}}")
    squash.append(f"{at(JUMPING)},100%{{transform:none}}")
    return "".join(path), "".join(squash), "0%{transform:none}" + "".join(kick) + "100%{transform:none}"


def confetti(colours):
    """Contribution squares burst from today's column when he lands, then twice more."""
    def at(seconds):
        return f"{seconds / LOOP * 100:.2f}%"

    frames = []
    for start in (JUMPING - .15, JUMPING + 3.5, JUMPING + 7):
        rest = "transform:none;animation-timing-function:cubic-bezier(.1,.7,.4,1)"
        frames.append(
            f"{at(start)}{{opacity:0;{rest}}}{at(start + .03)}{{opacity:1;{rest}}}"
            f"{at(start + .7)}{{opacity:1;transform:translate(var(--x),var(--y)) rotate(160deg);animation-timing-function:ease-in}}"
            f"{at(start + 2.3)}{{opacity:0;transform:translate(calc(var(--x)*1.25),30px) rotate(420deg)}}")
    x, y = spot(last)
    bits = []
    for n in range(26):
        angle, reach = math.radians(95 + n * 73 % 80), 62 + n * 37 % 60
        dx = math.cos(angle) * reach * 1.5 if n % 5 else 6 + n  # every fifth goes right, inside the margin
        dy = -min(58 + n * 7 % 27, math.sin(angle) * reach + 22)  # stays below the text
        bits.append(f'<rect class="bit" style="--x:{dx:.0f}px;--y:{dy:.0f}px" x="{x - 4:.1f}" y="{y - 20:.1f}" '
                    f'width="8" height="8" rx="2" fill="{colours[n % len(colours)]}"/>')
    return "0%{opacity:0}" + "".join(frames) + "100%{opacity:0}", "".join(bits)


def draw(theme):
    t = THEMES[theme]
    path, squash, kick = timeline()
    burst, bits = confetti(t["ramp"][2:] + [SCARF])
    x, y = spot(last)
    run = f"{LOOP}s linear infinite"

    def pct(seconds):
        return f"{seconds / LOOP * 100:.2f}%"

    css = f"""
text{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}}
.path{{transform:translate({x:.1f}px,{y:.1f}px);animation:path {run},fade {run}}}
@keyframes path{{{path}}}
@keyframes fade{{0%{{opacity:0}}1%,98.5%{{opacity:1}}100%{{opacity:0}}}}
.squash{{animation:squash {run}}}
@keyframes squash{{{squash}}}
.legA,.legB{{animation:kick {run}}}
@keyframes kick{{{kick}}}
.col{{animation:press {LOOP}s ease-out infinite}}
@keyframes press{{0%{{transform:none}}{pct(.08)}{{transform:translateY(7px)}}{pct(.3)}{{transform:translateY(-2px)}}{pct(.45)},100%{{transform:none}}}}
{STYLE}
.shades{{animation:shades {LOOP}s ease-in infinite}}
@keyframes shades{{0%,{pct(SHADES_ON - .05)}{{opacity:0;transform:translateY(-150px)}}{pct(SHADES_ON)}{{opacity:1;transform:translateY(-150px)}}{pct(SHADES_ON + .35)},100%{{opacity:1;transform:none}}}}
.bit{{opacity:0;transform-box:fill-box;transform-origin:center;animation:burst {run}}}
@keyframes burst{{{burst}}}
@keyframes blink{{0%,95%,100%{{transform:none}}97.5%{{transform:scaleY(.1)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""
    landed = {}
    for k, stone in enumerate(stones[1:]):
        for i in (stone - 1, stone, stone + 1):
            landed.setdefault(i, (k + LAND) * HOP)
        landed[stone] = (k + LAND) * HOP
    cols = []
    for i, days in enumerate(weeks):
        x = LEFT + i * PITCH
        counts = {d["weekday"]: d["contributionCount"] for d in days}
        cells = "".join(
            f'<rect x="{x}" y="{tops[i] + r * PITCH:.1f}" width="{CELL}" height="{CELL}" rx="2.5" '
            f'fill="{t["ramp"][level(counts[r])]}"/>' for r in range(7) if r in counts)
        press = f' class="col" style="animation-delay:{landed[i] - LOOP:.2f}s"' if i in landed else ""
        cols.append(f"<g{press}>{cells}</g>")
    months = [f'<text x="{LEFT + i * PITCH}" y="{H - 6}" font-size="11" fill="{t["sub"]}">{name}</text>' for i, name in labels]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Kan jumping month by month up a year of GitHub contributions">
<style>{css}</style>
<filter id="o" x="-30%" y="-15%" width="160%" height="130%"><feMorphology in="SourceAlpha" operator="dilate" radius="4" result="d"/><feFlood flood-color="{t['outline']}"/><feComposite in2="d" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<text x="{LEFT}" y="28" font-size="27" font-weight="700" fill="{t['ink']}">Kan Kunnawat</text>
<text x="{LEFT + last * PITCH + CELL}" y="28" text-anchor="end" font-size="14" fill="{t['sub']}">{cal['totalContributions']:,} contributions in the last year</text>
{''.join(cols)}{''.join(months)}
{bits}<g class="path"><g class="squash"><g transform="{PLACE}" filter="url(#o)"><g stroke="#16181d" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">{CHARACTER}</g></g></g></g>
</svg>"""


for name in THEMES:
    (OUT / f"banner-{name}.svg").write_text(draw(name))
