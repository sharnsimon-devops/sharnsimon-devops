"""Tiny 3D engine that bakes animated scenes into SVG.

GitHub strips JavaScript and CSS from READMEs, so every camera position is
projected ahead of time and written out as SMIL keyframes. Standard library only.

Axes: x right, y up, z towards the viewer. The camera stays in the +x/+y/+z
octant, so each box shows exactly three faces and the draw order never changes.
"""
import math

# (top, front, side)
ICE = ("#FFFFFF", "#CDD5FF", "#93A0FA")
LIME = ("#F0FFA8", "#D2FF3C", "#8DBE0C")
CORAL = ("#FFB59C", "#FF5B2E", "#C23208")
SLAB = ("#3346F5", "#1020B4", "#0B1792")
STEEL = ("#6F80FF", "#3C4FF0", "#2433C4")
INK = ("#101A86", "#0A1168", "#070C50")
BG = "#1727D6"

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01111 10000 10000 10000 10000 10000 01111", "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01111 10000 10000 10011 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "111 010 010 010 010 010 111", "J": "00111 00001 00001 00001 00001 10001 01110",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001", "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "010 110 010 010 010 010 111",
    "2": "01110 10001 00001 00110 01000 10000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "10010 10010 10010 11111 00010 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "01110 10000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00001 01110",
    " ": "000 000 000 000 000 000 000", "<": "0001 0010 0100 1000 0100 0010 0001",
    ">": "1000 0100 0010 0001 0010 0100 1000", "/": "00001 00001 00010 00100 01000 10000 10000",
    "-": "000 000 000 111 000 000 000", ",": "00 00 00 00 00 01 10",
}


def glyph_rects(text):
    """Pixel text as merged (x, y, w, h) rectangles, y up. Returns rects, width."""
    out, cx = [], 0
    for ch in text:
        rows = FONT[ch].split()
        cells = {(x, 6 - r) for r, row in enumerate(rows) for x, v in enumerate(row) if v == "1"}
        while cells:
            best = None
            for (x, y) in cells:
                for horiz in (0, 1):
                    n = 1
                    while ((x + n, y) if horiz else (x, y + n)) in cells:
                        n += 1
                    cand = (n, horiz, -x, -y)
                    if best is None or cand > best:
                        best = cand
            n, horiz, x, y = best[0], best[1], -best[2], -best[3]
            w, h = (n, 1) if horiz else (1, n)
            cells -= {(x + i, y + j) for i in range(w) for j in range(h)}
            out.append((cx + x, y, w, h))
        cx += len(rows[0]) + 1
    return out, cx - 1


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def track(points):
    """Eased keyframes [(t, value or tuple)] -> function of t in 0..1."""
    def f(t):
        if t <= points[0][0]:
            return points[0][1]
        for (a, va), (b, vb) in zip(points, points[1:]):
            if t <= b:
                u = ease((t - a) / (b - a)) if b > a else 1
                if isinstance(va, tuple):
                    return tuple(p + (q - p) * u for p, q in zip(va, vb))
                return va + (vb - va) * u
        return points[-1][1]
    f.times = [p[0] for p in points]
    return f


class Box:
    """pos = min corner, size = (w, h, d). move/grow are functions of t in 0..1."""
    def __init__(s, pos, size, mat=ICE, move=None, grow=None, show=None, mats=None, alpha=1, faces="xzy", dense=0):
        s.pos, s.size, s.mat, s.move, s.grow = pos, size, mat, move, grow
        s.show, s.mats, s.alpha, s.faces, s.dense = show, mats, alpha, faces, dense
        s.animated = bool(move or grow)
        a, b = (show or (0, 1))
        cs = [s.at(a + (b - a) * i / 40) for i in range(41)] if s.animated else [s.at(0)]
        s.lo = [min(c[0][i] for c in cs) for i in range(3)]
        s.hi = [max(c[1][i] for c in cs) for i in range(3)]

    def at(s, t):
        p, z = s.pos, s.size
        if s.move:
            m = s.move(t)
            p = tuple(a + b for a, b in zip(p, m))
        if s.grow:
            z = s.grow(t)
        return p, tuple(a + b for a, b in zip(p, z))


def behind(a, b):
    """1 if a must be painted before b, -1 if after, 0 if it does not matter."""
    f = r = False
    for i in range(3):
        if a.hi[i] <= b.lo[i] + 1e-6:
            f = True
        elif b.hi[i] <= a.lo[i] + 1e-6:
            r = True
    return 0 if f == r else (1 if f else -1)


class Scene:
    def __init__(s, cx, cy, zoom, target=(0, 0, 0), dist=90, yaw=30, sway=9, pitch=26, dur=12, frames=16, phase=0):
        s.cx, s.cy, s.zoom, s.target, s.dist = cx, cy, zoom, target, dist
        s.yaw, s.sway, s.pitch, s.dur, s.frames, s.phase = yaw, sway, pitch, dur, frames, phase
        s.boxes = []

    def add(s, *a, **k):
        s.boxes.append(Box(*a, **k))

    def text(s, txt, at, cell, depth, mat, flat=False, **k):
        """Standing voxel text, or flat text painted on the ground."""
        rects, w = glyph_rects(txt)
        x0, y0, z0 = at
        for x, y, rw, rh in rects:
            if flat:
                s.add((x0 + x * cell, y0, z0 - (y + rh) * cell), (rw * cell, depth, rh * cell), mat, faces="y", **k)
            else:
                s.add((x0 + x * cell, y0 + y * cell, z0), (rw * cell, rh * cell, depth), mat, **k)
        return w * cell

    def project(s, p, t):
        yaw = math.radians(s.yaw + s.sway * math.sin(2 * math.pi * (t + s.phase)))
        pit = math.radians(s.pitch)
        x, y, z = (p[i] - s.target[i] for i in range(3))
        cx = x * math.cos(yaw) - z * math.sin(yaw)
        zz = x * math.sin(yaw) + z * math.cos(yaw)
        cy = y * math.cos(pit) - zz * math.sin(pit)
        depth = s.dist - (zz * math.cos(pit) + y * math.sin(pit))
        k = s.zoom * s.dist / depth
        return s.cx + cx * k, s.cy - cy * k

    def face(s, box, which, t):
        (x0, y0, z0), (x1, y1, z1) = box.at(t)
        c = {"y": [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
             "z": [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
             "x": [(x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)]}[which]
        pts = [tuple(round(v * 10) for v in s.project(p, t)) for p in c]
        d = "M%d %dl" % pts[0]
        rel = []
        for a, b in zip(pts, pts[1:]):
            rel += [b[0] - a[0], b[1] - a[1]]
        return d + "".join((str(v) if i == 0 or v < 0 else " " + str(v)) for i, v in enumerate(rel)) + "z"

    def order(s):
        n = len(s.boxes)
        after, need = [[] for _ in range(n)], [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                r = behind(s.boxes[i], s.boxes[j])
                if r > 0:
                    after[i].append(j); need[j] += 1
                elif r < 0:
                    after[j].append(i); need[i] += 1
        left, out = set(range(n)), []
        while left:
            free = [i for i in left if need[i] == 0]
            # prefer a neighbour with the same material so paths can merge
            last = s.boxes[out[-1]].mat if out else None
            i = min(free or left, key=lambda i: (s.boxes[i].mat is not last if free else need[i], i))
            left.discard(i); out.append(i)
            for j in after[i]:
                need[j] -= 1
        return [s.boxes[i] for i in out]

    def render(s, still=None):
        base = [i / s.frames for i in range(s.frames + 1)] if s.sway else [0, 1]
        runs = []  # [key, fill, alpha, show, mats-face, times, [(box, face)]]
        for b in s.order():
            a, z = b.show or (0, 1)
            if still is not None:
                if not a <= still < z:
                    continue
            if b.animated:
                n = b.dense or 60
                times = sorted({round(i / n, 4) for i in range(n + 1)} |
                               {round(t, 4) for f in (b.move, b.grow) for t in getattr(f, "times", []) if 0 <= t <= 1})
                if b.show:
                    times = [0] + [t for t in times if a < t < z] + [1]
                    times = sorted(set(times) | {round(a, 4), round(z, 4)})
            else:
                times = base
            for f in b.faces:
                i = "yzx".index(f)
                fill = b.mat[i]
                mats = tuple((t, m[i]) for t, m in b.mats) if b.mats else None
                key = (fill, b.alpha, b.show, mats, tuple(times))
                if runs and runs[-1][0] == key:
                    runs[-1][1].append((b, f))
                else:
                    runs.append((key, [(b, f)]))
        out = []
        for (fill, alpha, show, mats, times), items in runs:
            def d(t):
                return "".join(s.face(b, f, t) for b, f in items)
            if still is not None:
                if mats:
                    fill = [m for t, m in mats if t <= still][-1]
                out.append(f'<path fill="{fill}" stroke="{fill}"' + (f' opacity="{alpha}"' if alpha != 1 else "") + f' d="{d(still)}"/>')
                continue
            clamp = (lambda t: min(max(t, show[0]), show[1])) if show else (lambda t: t)
            vals = [d(clamp(t)) for t in times]
            kt = "" if times == tuple(base) else ' keyTimes="%s"' % ";".join(f"{t:g}" for t in times)
            o = f'<path fill="{fill}" stroke="{fill}"' + (f' opacity="{alpha}"' if alpha != 1 else "") + f' d="{vals[0]}">'
            if len(set(vals)) > 1:
                o += f'<animate attributeName="d" dur="{s.dur}s" repeatCount="indefinite"{kt} values="{";".join(vals)}"/>'
            if mats:
                o += discrete("fill", mats, s.dur) + discrete("stroke", mats, s.dur)
            if show:
                a, z = show
                steps = ([(0, 0)] if a > 0 else []) + [(a, alpha)] + ([(z, 0)] if z < 1 else [])
                o += discrete("opacity", steps, s.dur)
            out.append(o + "</path>")
        return '<g transform="scale(.1)" stroke-width="5" stroke-linejoin="round">' + "".join(out) + "</g>"


def discrete(attr, steps, dur):
    return (f'<animate attributeName="{attr}" calcMode="discrete" dur="{dur}s" repeatCount="indefinite" '
            f'keyTimes="{";".join(f"{t:g}" for t, _ in steps)}" values="{";".join(str(v) for _, v in steps)}"/>')


def svg(w, h, title, body, bg=BG, top=0, bottom=0):
    """top and bottom are corner radii. Panels stretch to their box so stacked ones meet without a seam."""
    d = (f"M0 {top}Q0 0 {top} 0H{w - top}Q{w} 0 {w} {top}V{h - bottom}Q{w} {h} {w - bottom} {h}H{bottom}Q0 {h} 0 {h - bottom}z")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none" role="img">'
            f'<title>{title}</title><clipPath id="c"><path d="{d}"/></clipPath>'
            f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</g></svg>')
