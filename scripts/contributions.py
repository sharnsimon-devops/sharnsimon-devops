"""Draws the last year of GitHub activity as two animated 3D scenes:
assets/contributions.svg (one tower per active day) and assets/commits.svg
(one column per month). Run nightly by .github/workflows/city.yml.
Needs GITHUB_TOKEN and GITHUB_USER, or --file with saved API output.
"""
import json, os, pathlib, sys, urllib.request
from voxel import BG, ICE, INK, LIME, SLAB, STEEL, Scene, glyph_rects, svg, track

QUERY = """query($u:String!){user(login:$u){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}
commitContributionsByRepository(maxRepositories:100){contributions(first:100){nodes{occurredAt commitCount}}}}}}"""
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": os.environ["GITHUB_USER"]}}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors") or not (data.get("data") or {}).get("user"):
        sys.exit(f"GitHub API error: {data.get('errors')}")
    return data["data"]["user"]["contributionsCollection"]


def label(text, x, y, px, fill, right=False):
    rects, w = glyph_rects(text)
    if right:
        x -= w * px
    d = "".join(f"M{x + a * px:g} {y - (b + h) * px:g}h{w * px:g}v{h * px:g}h{-w * px:g}z" for a, b, w, h in rects)
    return f'<path fill="{fill}" d="{d}"/>'


def plural(n, word):
    return f"{n:,} {word}" + ("" if n == 1 else "S")


def contributions(data, still):
    cal = data["contributionCalendar"]
    weeks = cal["weeks"]
    n = len(weeks)
    s = Scene(440, 232, 14.4, target=(0, 1, 0), dist=95, yaw=15, sway=8, pitch=35, dur=14, frames=14)
    s.add((-n / 2 - 1, -1.4, -5), (n + 2, 1.4, 11.4), SLAB)
    days = [(i, d) for i, w in enumerate(weeks) for d in w["contributionDays"]]
    top = max((d["contributionCount"] for _, d in days), default=0)
    seen, last = None, -9
    for i, d in days:
        month = int(d["date"][5:7])
        if month != seen and i - last >= 4:
            if i < n - 3:
                s.text(MONTHS[month - 1], (i - n / 2, .02, 6.1), .2, .01, ICE, flat=True)
                last = i
            seen = month
    for i, d in days:
        x, z, c = i - n / 2, d["weekday"] - 3.5, d["contributionCount"]
        if not c:
            s.add((x + .12, 0, z + .12), (.76, .01, .76), INK, faces="y")
            continue
        share = (c / top) ** .45  # eased so one huge day does not flatten the rest
        mat = LIME if share > .6 else ICE if share > .25 else STEEL
        h = .8 + 6.4 * share
        delay = .01 + .16 * i / n
        rise = track([(0, (.84, .05, .84)), (delay, (.84, .05, .84)), (delay + .07, (.84, h, .84)),
                      (.95, (.84, h, .84)), (1, (.84, .05, .84))])
        s.add((x + .08, 0, z + .08), (.84, h, .84), mat, grow=rise, dense=28)
    active = sum(1 for _, d in days if d["contributionCount"])
    out = s.render(still) + label(plural(cal["totalContributions"], "CONTRIBUTION"), 28, 56, 4, "#D2FF3C")
    if top:
        best = max((d for _, d in days), key=lambda d: d["contributionCount"])
        _, m, day = best["date"].split("-")
        out += label(f"{plural(active, 'ACTIVE DAY')}, BUSIEST {int(day)} {MONTHS[int(m) - 1]} WITH {top}", 28, 414, 2, "#D5DBFF")
    return out


def commits(data, still):
    per = {}
    for repo in data["commitContributionsByRepository"]:
        for node in repo["contributions"]["nodes"]:
            key = node["occurredAt"][:7]
            per[key] = per.get(key, 0) + node["commitCount"]
    end = data["contributionCalendar"]["weeks"][-1]["contributionDays"][-1]["date"]
    y, m = int(end[:4]), int(end[5:7])
    months = [((y * 12 + m - 1 - k) // 12, (y * 12 + m - 1 - k) % 12 + 1) for k in range(11, -1, -1)]
    vals = [per.get(f"{a}-{b:02d}", 0) for a, b in months]
    top = max(vals) or 1
    s = Scene(440, 256, 14.2, target=(0, 4.4, 0), dist=110, yaw=13, sway=8, pitch=24, dur=12, frames=16)
    s.add((-27, -1.4, -4), (54, 1.4, 9.5), SLAB)
    for i, ((_, b), v) in enumerate(zip(months, vals)):
        cx = -24.2 + i * 4.4
        w = glyph_rects(MONTHS[b - 1])[1] * .2
        s.text(MONTHS[b - 1], (cx - w / 2, .02, 4.4), .2, .01, ICE, flat=True)
        if not v:
            s.add((cx - 1.4, 0, -1.6), (2.8, .02, 2.8), INK, faces="y")
            continue
        h = max(.35, 11.5 * v / top)
        a = .02 + i * .022
        mat = LIME if v == top else STEEL
        s.add((cx - 1.4, 0, -1.6), (2.8, h, 2.8), mat, dense=40,
              grow=track([(0, (2.8, .05, 2.8)), (a, (2.8, .05, 2.8)), (a + .1, (2.8, h, 2.8)), (.95, (2.8, h, 2.8)), (1, (2.8, .05, 2.8))]))
        num = str(v)
        w = glyph_rects(num)[1] * .28
        s.text(num, (cx - w / 2, h + .9, -.4), .28, .3, ICE, show=(round(a + .1, 4), .95))
    total = sum(vals)
    return s.render(still) + label(plural(total, "COMMIT"), 28, 56, 4, "#D2FF3C") + label("BY MONTH, PUBLIC REPOSITORIES", 28, 414, 2, "#D5DBFF")


def main():
    data = json.load(open(sys.argv[2])) if "--file" in sys.argv else fetch()
    for folder, still in ((ASSETS, None), (ASSETS / "still", .75)):
        folder.mkdir(parents=True, exist_ok=True)
        for name, draw, title in (("contributions", contributions, "A year of GitHub contributions, one tower per active day"),
                                  ("commits", commits, "Commits per month over the last year")):
            (folder / f"{name}.svg").write_text(svg(880, 440, title, draw(data, still), BG))


if __name__ == "__main__":
    main()
