"""Turns the last year of GitHub contributions into an animated 3D city.

Run by .github/workflows/city.yml. Needs GITHUB_TOKEN and GITHUB_USER.
`--empty` draws the vacant lot that shows until the first run.
"""
import json, os, pathlib, sys, urllib.request
from voxel import BG, ICE, INK, LIME, SLAB, STEEL, Scene, glyph_rects, svg

QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date weekday contributionCount}}}}}}"""
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"u": os.environ["GITHUB_USER"]}}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors") or not data.get("data", {}).get("user"):
        sys.exit(f"GitHub API error: {data.get('errors')}")
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def label(text, x, y, px, fill, right=False):
    rects, w = glyph_rects(text)
    if right:
        x -= w * px
    d = "".join(f"M{x + a * px:g} {y - (b + h) * px:g}h{w * px:g}v{h * px:g}h{-w * px:g}z" for a, b, w, h in rects)
    return f'<path fill="{fill}" d="{d}"/>'


def draw(cal, still):
    s = Scene(440, 232, 14.6, target=(0, 1, 0), dist=95, yaw=15, sway=8, pitch=35, dur=14, frames=14)
    weeks = cal["weeks"]
    n = len(weeks)
    s.add((-n / 2 - 1, -1.4, -5), (n + 2, 1.4, 10), SLAB)
    days = [(i, d) for i, w in enumerate(weeks) for d in w["contributionDays"]]
    top = max((d["contributionCount"] for _, d in days), default=0)
    for i, d in days:
        x, z, c = i - n / 2, d["weekday"] - 3.5, d["contributionCount"]
        if not c:
            s.add((x + .12, 0, z + .12), (.76, .01, .76), INK, faces="y")
            continue
        share = c / top
        mat = LIME if share > .66 else ICE if share > .33 else STEEL
        s.add((x + .08, 0, z + .08), (.84, .7 + 5.6 * share ** .7, .84), mat)
    out = s.render(still)
    total = cal.get("totalContributions")
    if total is None:
        return out + label("VACANT LOT", 852, 54, 4, "#FFFFFF", True) + label("BUILDING STARTS ON THE FIRST WORKFLOW RUN", 28, 384, 2, "#D5DBFF")
    out += label(f"{total:,} CONTRIBUTIONS", 852, 54, 4, "#D2FF3C", True)
    if top:
        best = max((d for _, d in days), key=lambda d: d["contributionCount"])
        _, m, day = best["date"].split("-")
        out += label(f"TALLEST TOWER {top} ON {int(day)} {MONTHS[int(m) - 1]}", 28, 384, 2, "#D5DBFF")
    return out


def main():
    if "--empty" in sys.argv:
        cal = {"weeks": [{"contributionDays": [{"weekday": d, "contributionCount": 0} for d in range(7)]} for _ in range(53)]}
    elif "--file" in sys.argv:
        cal = json.load(open(sys.argv[sys.argv.index("--file") + 1]))
    else:
        cal = fetch()
    for folder, still in ((ASSETS, None), (ASSETS / "still", .75)):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "city.svg").write_text(svg(880, 410, "The last year of GitHub contributions as a 3D city", draw(cal, still), BG))


if __name__ == "__main__":
    main()
