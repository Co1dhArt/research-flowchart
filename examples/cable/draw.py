#!/usr/bin/env python3
"""Native vector illustration. Windows fonts, pip install reportlab pypdfium2 pillow."""

from math import sin, cos, atan2, pi
from pathlib import Path
from xml.sax.saxutils import escape
from contextlib import contextmanager
import os
import re
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import pypdfium2 as pdfium

base = Path(__file__).resolve().parent
out = base / "build" / "cable"
out.parent.mkdir(exist_ok=True)
W, H = 1660, 1040
k = 72 / 254
fonts = Path(os.getenv("WINDIR", "C:/Windows")) / "Fonts"
required_fonts = ["simsun.ttc", "times.ttf", "msyhbd.ttc", "timesbd.ttf"]
missing = [name for name in required_fonts if not (fonts / name).is_file()]
if missing:
    raise SystemExit(
        f"Missing fonts in {fonts}: {', '.join(missing)}. See README.en.md for requirements."
    )
for tag, f in [
    ("cn", "simsun.ttc"),
    ("en", "times.ttf"),
    ("b", "msyhbd.ttc"),
    ("eb", "timesbd.ttf"),
]:
    fm.registerFont(TTFont(tag, str(fonts / f), subfontIndex=0))
c = Canvas(str(out.with_suffix(".pdf")), pagesize=(W * k, H * k), invariant=1)
c.setTitle("指尖视触觉反馈引导线缆跟随与插头插入")
c.setAuthor("Scientific illustration")
c.transform(k, 0, 0, -k, 0, H * k)
c.setLineCap(1)
c.setLineJoin(1)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="166mm" height="104mm" viewBox="0 0 {W} {H}" stroke-linecap="round" stroke-linejoin="round"><title>指尖视触觉反馈引导线缆跟随与插头插入</title>'
]
ink = "#24364B"
black = "#101722"
wire = "#435974"
white = "#FFFFFF"
blue = "#237CC3"
gold = "#CB830E"
teal = "#23817E"
shell = "#445D7A"
sl = "#6986A4"
side = "#293D57"
steel = "#C2D5E7"
pale = "#EDF5FA"
gel = "#AAE8DE"
gelSide = "#5DBDB5"
red = "#ED6C59"
redEdge = "#A63D36"
violet = "#72578F"


# SVG and PDF share one 1660 × 1040 coordinate system.
def fmt(v):
    return str(round(v, 3))


@contextmanager
def G(name="", x=0, y=0, a=0, s=1, sy=None):
    if sy is None:
        sy = s
    c.saveState()
    c.translate(x, y)
    c.rotate(a)
    c.scale(s, sy)
    svg.append(
        "<g "
        + (f'id="{name}" ' if name else "")
        + f'transform="translate({x} {y}) rotate({a}) scale({s} {sy})">'
    )
    yield
    svg.append("</g>")
    c.restoreState()


def style(f, stroke, w, dash):
    if f:
        c.setFillColor(HexColor(f))
    if stroke:
        c.setStrokeColor(HexColor(stroke))
    c.setLineWidth(w)
    c.setDash(dash or [])
    return f' fill="{f or "none"}" stroke="{stroke or "none"}" stroke-width="{w}"' + (
        ' stroke-dasharray="' + " ".join(map(str, dash)) + '"' if dash else ""
    )


def box(x, y, w, h, f, stroke=None, r=0, lw=2, dash=None):
    sty = style(f, stroke, lw, dash)
    c.roundRect(x, y, w, h, r, stroke=int(bool(stroke)), fill=int(bool(f)))
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"{sty}/>')


def ell(x, y, w, h, f, stroke=None, lw=2):
    sty = style(f, stroke, lw, None)
    c.ellipse(x - w, y - h, x + w, y + h, stroke=int(bool(stroke)), fill=int(bool(f)))
    svg.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}"{sty}/>')


def dot(x, y, r, f, stroke=None, w=2):
    ell(x, y, r, r, f, stroke, w)


def path(d, f=None, stroke=ink, w=2, dash=None):
    sty = style(f, stroke, w, dash)
    p = c.beginPath()
    for cmd, q in re.findall(r"([MLCQZ])([^MLCQZ]*)", d):
        z = list(map(float, q.split()))
        if cmd == "M":
            p.moveTo(*z)
            X, Y = z
        elif cmd == "L":
            for a, b in zip(z[0::2], z[1::2]):
                p.lineTo(a, b)
                X, Y = a, b
        elif cmd == "Q":
            a, b, u, v = z
            p.curveTo(
                (X + 2 * a) / 3, (Y + 2 * b) / 3, (u + 2 * a) / 3, (v + 2 * b) / 3, u, v
            )
            X, Y = u, v
        elif cmd == "C":
            p.curveTo(*z)
            X, Y = z[-2:]
        else:
            p.close()
    c.drawPath(p, stroke=int(bool(stroke)), fill=int(bool(f)))
    svg.append(f'<path d="{d}"{sty}/>')


def line(x, y, u, v, stroke=wire, w=2, dash=None):
    path(f"M{x} {y}L{u} {v}", None, stroke, w, dash)


def tip(x, y, a, stroke=wire, n=13):
    with G("", x, y, a):
        path(f"M0 0L{-n} {-n * 0.55}L{-n} {n * 0.55}Z", stroke, None)


def arrow(x, y, u, v, stroke=wire, w=3, n=14, dash=None):
    a = atan2(v - y, u - x)
    line(x, y, u - cos(a) * n * 0.65, v - sin(a) * n * 0.65, stroke, w, dash)
    tip(u, v, a * 180 / pi, stroke, n)


def text(x, y, t, z=30, b=False, color=black, align="middle", maxw=None):
    runs = []
    for m in re.findall(r"[a-zA-Z0-9.() ]+|[^a-zA-Z0-9.() ]+", t):
        en = m.isascii()
        face = ("eb" if b else "en") if en else ("b" if b else "cn")
        fam = (
            "Times New Roman,serif"
            if en
            else (
                "Microsoft YaHei,SimHei,sans-serif" if b else "SimSun,Songti SC,serif"
            )
        )
        h = z * (1.08 if en else 1)
        runs.append((m, h, face, fam, fm.stringWidth(m, face, h)))
    tw = sum(r[-1] for r in runs)
    if maxw and tw > maxw:
        print("wide", t, tw, maxw)
    u = x - (tw / 2 if align == "middle" else 0)
    c.saveState()
    c.setFillColor(HexColor(color))
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(0.35)
    svg.append(f'<g aria-label="{escape(t)}">')
    for m, h, face, fam, width in runs:
        v = y + z * (0.34 if face == "cn" else 0.35 if face != "b" else 0.37)
        c.saveState()
        c.translate(u, v)
        c.scale(1, -1)
        obj = c.beginText(0, 0)
        obj.setFont(face, h)
        obj.setTextRenderMode(0 if b else 2)
        obj.textOut(m)
        c.drawText(obj)
        c.restoreState()
        svg.append(
            f'<text x="{fmt(u)}" y="{fmt(v)}" font-family="{fam}" font-size="{fmt(h)}" font-weight="{700 if b else 400}" fill="{color}" stroke="{color}" stroke-width="{0 if b else 0.35}" xml:space="preserve">{escape(m)}</text>'
        )
        u += width
    c.restoreState()
    svg.append("</g>")


def heading(x, y, t, col):
    box(x, y - 17, 7, 36, col, r=3)
    text(x + 21, y, t, 37, True, black, "start")


def panel(x, y, w, h, t, kind=0, z=30):
    f, stroke = [
        ("#E8F4FC", "#77A7C7"),
        ("#EDE4F6", "#A187B6"),
        ("#F9F7FC", "#AEA4C3"),
    ][kind]
    box(x, y, w, h, f, stroke, 12, 2.2)
    ts = t.split("|")
    for j, a in enumerate(ts):
        text(
            x + w / 2,
            y + h / 2 + (j - (len(ts) - 1) / 2) * (z + 7),
            a,
            z,
            False,
            black,
            maxw=w - 10,
        )


# Components reused across the overview and the insertion sequence.
def bolt(x, y, r):
    dot(x, y, r, steel, ink, 1.8)
    dot(x, y, r * 0.55, sl)
    line(x - r * 0.3, y + r * 0.25, x + r * 0.3, y - r * 0.25, ink, 1.6)


def cable(d, w=16):
    path(d, None, redEdge, w + 2.8)
    path(d, None, red, w)
    with G("", 0, -w * 0.22):
        path(d, None, "#FFAA91", w * 0.21)


def jack(x, y, s=1, a=0, inserted=False):
    with G("", x, y, a, s):
        if inserted:
            path("M43 -10L72 -10Q76 0 72 10L43 10Z", "#B9C7D4", ink, 2.5)
            box(55, -7, 16, 5, white, r=2)
        else:
            box(43, -10, 84, 20, "#B9C7D4", ink, 9, 2.5)
            box(55, -7, 66, 5, white, r=2)
            for q in (75, 92, 110):
                box(q, -10, 4, 20, ink)
        box(-36, -10, 30, 20, side, ink, 4, 2)
        for q in (-31, -24, -17):
            line(q, -9, q, 9, sl, 2.6)
        path(
            "M-12 -13L-2 -17 47 -17Q54 -17 54 -10L54 10Q54 17 47 17L-2 17 -12 13Z",
            side,
            ink,
            2.7,
        )
        box(-1, -13, 49, 9, sl, r=4)
        line(44, -14, 44, 14, "#8EA4BA", 2)


def tactile(x, y, mode):
    """Draw the same contact with no overlay (0), marker motion (1), or pose (2)."""
    with G(["original-contact", "marker-motion", "pose-axis"][mode], x, y):
        box(0, 0, 284, 144, "#DBF3F0", "#418D94", 16, 2.6)
        with G("", 159, 72, -18):
            ell(0, 0, 114, 22, "#C7DBF3")
            ell(0, 0, 111, 17, "#A7B7E6", "#8999D0", 1.5)
            ell(0, 0, 101, 10, "#B9C6F1")
        orig = [(23 + 34 * i, 20 + 26 * j) for j in range(5) for i in range(8)]
        selected = {
            (1, 3): (15, 9),
            (2, 2): (15, 10),
            (3, 2): (16, 9),
            (4, 2): (14, 8),
            (5, 1): (16, 11),
            (6, 1): (13, 8),
        }
        for k1, (u, v) in enumerate(orig):
            key = (k1 % 8, k1 // 8)
            dx, dy = selected.get(key, (0, 0))
            a = u + dx
            b = v + dy
            if mode == 1 and key in selected:
                dot(u, v, 4.1, white, wire, 1.8)
                arrow(u + 3, v + 2, a - 3, b - 2, gold, 2.5, 7)
            dot(a, b, 4.1 if key in selected else 3.45, ink if mode != 2 else "#8EADB7")
        if mode == 2:
            line(142, 8, 142, 136, "#3F6770", 2.4, [7, 6])
            with G("", 159, 72, -18):
                ell(0, 0, 113, 20, None, "#5D5796", 2)
                line(-105, 0, 105, 0, ink, 2.7)
                dot(0, 0, 6.5, ink, white, 2)


def finger():
    # Local tip at x=0, positive x points outwards.
    path("M36 -57L61 -50 66 -43 66 43 58 51 37 55Z", side, ink, 2.4)
    box(40, -44, 15, 88, sl, ink, 4, 1.8)
    path(
        "M4 -36Q6 -55 21 -58L41 -58Q47 -58 47 -49L47 48Q47 57 39 57L20 57Q5 54 4 38L0 11 0 -11Z",
        gel,
        ink,
        2.4,
    )
    path(
        "M32 -56L40 -56Q45 -56 45 -50L45 49Q45 55 38 55L28 55Q36 39 36 0Q36 -40 32 -56Z",
        gelSide,
        None,
    )
    path("M6 -29Q9 -50 21 -51L29 -51", None, "#F2FFFC", 4)
    line(58, -32, 58, 32, sl, 1.8)


def pair(x, y, a=0, n=18, s=1):
    with G("", x, y, a, s):
        for side1 in (-1, 1):
            with G("", side1 * n, 0, 0, side1, 1):
                finger()


def manip():
    # Side view of one fixed support and a two-finger end effector
    with G("ur5-wrist", 265, 155, -52):
        box(0, -33, 119, 66, steel, ink, 28, 3)
        box(45, -36, 33, 72, sl, ink, 6, 2.6)
        box(59, -34, 8, 68, pale)
        dot(108, 0, 47, sl, ink, 3)
        dot(107, -2, 35, pale, ink, 2.6)
        dot(107, -2, 25, "#A4CBE4", shell, 2)
        bolt(107, -2, 8)
        with G("", 108, 0, 45):
            path(
                "M31 -28L155 -28Q176 -27 176 0Q176 27 155 28L32 28Q50 0 31 -28Z",
                steel,
                ink,
                2.6,
            )
            path("M44 9L168 9Q164 23 154 25L37 25Z", "#9BB8D1", None)
            path("M44 -18L149 -18", None, pale, 6)
            ell(155, 0, 18, 27, "#8EB4D3", ink, 2.2)
            ell(158, 0, 11, 19, sl, ink, 1.7)
            text(95, -1, "UR5", 22, True, ink)
    with G("stationary-grip", 82, 300):
        path("M-54 60L-34 45 50 45 53 63 34 77 -54 77Z", sl, ink, 2.7)
        path("M-54 60L-34 45 50 45 34 60Z", steel, ink, 2.4)
        box(-24, 16, 48, 41, shell, ink, 3, 2.5)
        box(-13, 25, 11, 30, sl)
        box(-39, -38, 76, 77, side, ink, 6, 2.6)
        for i in [-1, 1]:
            with G("", i * 6, 0, 0, i, 1):
                path("M0 -32L10 -45 38 -45 38 19 28 31 0 31Z", steel, ink, 2.4)
                path("M0 -32L28 -32 38 -45 10 -45Z", pale, ink, 1.8)
                path("M28 -32L38 -45 38 19 28 31Z", sl, ink, 2)
                bolt(14, -15, 5)
    with G("moving-grip", 260, 300):
        box(-72, -163, 144, 84, shell, ink, 18, 3)
        path("M-72 -139L-49 -166 51 -166 73 -142Z", sl, ink, 2.5)
        box(-28, -147, 56, 22, side, ink, 6, 2)
        for i in [-1, 1]:
            with G("", 0, 0, 0, i, 1):
                path(
                    "M23 -98L50 -135 80 -119 109 -43 91 7 65 2 76 -52 58 -84 32 -50Z",
                    shell,
                    ink,
                    3.3,
                )
                path("M57 -130L80 -119 109 -43 91 7 74 2 92 -44Z", side, ink, 2.1)
                path("M23 -98L50 -135 64 -127 38 -91Z", sl, ink, 2)
                bolt(55, -112, 9)
                bolt(89, -42, 8)
        pair(0, 0, 0, 12, 1.04)
    cable(
        "M22 300C82 298 130 302 191 299C225 297 254 300 291 300C335 299 345 287 390 295",
        14,
    )
    jack(394, 295, 0.78, 7)
    # Fingers occlude a short segment of cable at each support.
    box(56, 283, 13, 33, steel, ink, 3, 2.1)
    for sign in [-1, 1]:
        with G("", 260, 300, 0, sign, 1):
            path("M14 -22L14 22", None, gel, 11)
            path("M10 -27Q5 0 10 27", None, ink, 2)
    line(252, 297, 268, 297, "#FFB5A2", 3)
    dot(260, 300, 31, None, white, 7)
    dot(260, 300, 31, None, gold, 3.7)
    text(84, 188, "固定夹爪", 30)
    arrow(84, 209, 84, 249, wire, 2.5, 11)
    text(444, 169, "活动夹爪", 30)
    path("M439 192L406 192 355 225", None, wire, 2.4)
    dot(355, 225, 4, wire)
    arrow(349, 346, 479, 346, blue, 4.6, 18)
    text(416, 376, "沿线移动", 29, False, ink)
    line(237, 323, 112, 443, gold, 2.2)
    line(283, 323, 391, 443, gold, 2.2)
    tactile(109, 443, 0)
    text(251, 615, "GelSight 触觉图像", 31, True)


def socket(x, y):
    with G("", x, y):
        path("M-9 -47L11 -66 61 -66 61 44 40 64 -9 50Z", steel, ink, 2.5)
        path("M-9 -47L11 -66 61 -66 40 -46Z", pale, ink, 2)
        path("M40 -46L61 -66 61 44 40 64Z", "#93ADC6", ink, 2)
        ell(9, 0, 16, 27, white, ink, 2.3)
        ell(9, 0, 11, 20, side, ink, 2)
        for i in (0, 1, 2):
            line(27 + i * 4, 29, 27 + i * 4, 42, sl, 1.6)


def hand(x, y, angle, inserted=False):
    with G("", x, y, angle):
        path(
            "M-127 -32L-102 -61 -36 -61 -2 -29 -25 -13 -74 -32 -111 -5Z",
            shell,
            ink,
            2.7,
        )
        path("M-127 32L-102 61 -36 61 -2 29 -25 13 -74 32 -111 5Z", shell, ink, 2.7)
        box(-147, -43, 44, 86, sl, ink, 6, 2.8)
        box(-136, -41, 12, 82, steel)
        bolt(-114, -25, 5)
        bolt(-114, 25, 5)
        cable("M-160 4C-135 -8 -98 0 -23 0", 13)
        jack(-9, 0, 0.93, inserted=inserted)
        for i in (-1, 1):
            with G("", -9, 0, 0, 1, i):
                path("M-48 -33L-30 -55 22 -55 37 -40 31 -30Z", sl, ink, 2.5)
                box(-31, -40, 67, 24, gel, ink, 7, 2.5)
                path("M-25 -34L28 -34", None, "#EDFFFA", 3)
                bolt(-18, -47, 4)
                line(5, -49, 18, -49, ink, 2)


# Assemble the scene. All paths start in the top-left coordinate system.
box(0, 0, W, H, white)
with G("contact-scene"):
    heading(24, 40, "指尖接触", teal)
    manip()
with G("two-control-paths"):
    heading(550, 40, "沿线移动时的两路反馈", violet)
    box(535, 77, 1103, 574, "#FCFBFE", "#AE97CA", 21, 2.3, [12, 9])
    line(551, 357, 1576, 357, "#BAA6CB", 2, [10, 8])
    for y, t in [(96, "夹持调节"), (376, "方向调节")]:
        box(562, y, 160, 47, "#EDE3F7", r=10)
        text(642, y + 23, t, 31, True, ink)
    with G("grip-regulation"):
        tactile(564, 160, 1)
        panel(886, 183, 246, 98, "标记点平均位移|（摩擦状态指标）", 0, 29)
        panel(1170, 196, 146, 72, "PD 控制", 1, 32)
        panel(1091, 99, 153, 49, "接触质量", 2, 30)
        arrow(1205, 148, 1205, 195)
        text(1278, 169, "修正目标", 26)
        arrow(848, 232, 885, 232)
        arrow(1132, 232, 1169, 232)
        arrow(1316, 232, 1363, 232)
        with G("gripper-aperture", 1468, 224):
            for i in [-1, 1]:
                box(i * 79 - 19, -49, 38, 98, None, "#8FA1AE", 9, 2, [6, 5])
            pair(0, 0, 0, 19, 1.02)
            dot(0, 0, 19, red, redEdge, 2.5)
            dot(-4, -4, 10, "#FF9380")
            arrow(-40, -77, -87, -77, blue, 3.4, 14)
            arrow(40, -77, 87, -77, blue, 3.4, 14)
            tip(-29, -77, 0, blue, 14)
            tip(29, -77, 180, blue, 14)
            text(0, 93, "调节夹爪开合", 31)
        dot(573, 330, 6, white, wire, 2)
        text(645, 330, "参考位置", 26)
        dot(727, 330, 5.5, ink)
        text(797, 330, "当前位置", 26)
        arrow(880, 330, 915, 330, gold, 3, 12)
        text(956, 330, "位移", 26)
    with G("pose-regulation"):
        tactile(564, 438, 2)
        panel(902, 403, 207, 85, "深度重建|接触区分割", 0, 29)
        panel(902, 525, 207, 67, "PCA 位姿估计", 0, 29)
        panel(1170, 525, 146, 67, "LQR 控制", 1, 30)
        arrow(848, 458, 901, 458)
        arrow(1006, 488, 1006, 524)
        arrow(1109, 558, 1169, 558)
        arrow(1316, 558, 1370, 558)
        with G("arm-steering", 1468, 495):
            pair(0, 0, 90, 8, 1.01)
            cable("M-105 15L95 -13", 14)
            arrow(53, 37, 117, 37, "#7E8B94", 2.6, 12, [7, 6])
            arrow(53, 37, 117, 8, blue, 4, 15)
            text(0, 113, "修正移动方向", 31)
        line(564, 616, 592, 616, "#5D5796", 3)
        text(658, 616, "压痕轮廓", 26)
        dot(746, 616, 5.8, ink)
        text(817, 616, "压痕中心", 26)
        line(905, 616, 942, 616, "#3F6770", 2.5, [6, 4])
        text(1023, 616, "指面中心线", 26)
with G("shared-feedback"):
    line(393, 515, 510, 515, wire, 3.7)
    path("M510 515L510 244Q510 232 522 232L552 232", None, wire, 3.7)
    tip(563, 232, 0, wire, 16)
    arrow(510, 515, 563, 515, wire, 3.7, 16)
    dot(510, 515, 7.5, wire)
    path(
        "M1578 141Q1596 141 1596 162L1596 337Q1596 359 1612 359Q1596 359 1596 381L1596 549Q1596 567 1578 567",
        None,
        wire,
        3.1,
    )
    path(
        "M1612 359L1612 672Q1612 694 1590 694L76 694Q54 694 54 672L54 537Q54 515 76 515L96 515",
        None,
        teal,
        3.3,
        [12, 8],
    )
    tip(109, 515, 0, teal, 15)
    box(739, 669, 384, 50, white, r=3)
    text(931, 694, "接触改变，更新触觉图像", 30, False, "#175E60")
with G("connector-sequence"):
    box(20, 739, 1618, 279, "#FFFAEF", r=22)
    box(48, 760, 218, 47, "#FFE7AB", r=9)
    text(157, 783, "触到插头时", 32, True, ink)
    line(438, 765, 438, 992, "#D7AC58", 2.3)
    with G("change-of-contour", 0, 0):
        with G("", 113, 886, -9):
            ell(0, 0, 71, 10, "#BFC6F4", "#8286B4", 1.8)
            ell(0, 0, 56, 5, "#A7B2E7")
        arrow(196, 886, 234, 886, "#866934", 3, 12)
        with G("", 325, 885, -9):
            path(
                "M-78 -7Q-26 -7 -15 -17C-2 -26 61 -25 74 -14Q89 0 74 14C61 25 -2 26 -15 17Q-26 7 -78 7Q-89 0 -78 -7Z",
                "#BBC6EF",
                "#8286B4",
                2,
            )
            ell(30, 0, 42, 15, "#A4B4EA")
            dot(-6, 0, 33, None, gold, 3)
        text(112, 968, "细线压痕", 29)
        text(328, 968, "护套变粗", 29)
    text(644, 784, "识别插头与姿态", 31, True, ink)
    text(1033, 784, "对准已标定插孔", 31, True, ink)
    text(1429, 784, "执行插入", 31, True, ink)
    with G("locate"):
        hand(679, 908, 13)
        dot(691, 911, 39, None, gold, 3.5)
    arrow(809, 909, 854, 909, wire, 3.5, 16)
    with G("align"):
        socket(1173, 908)
        hand(1034, 908, 0)
        line(1148, 908, 1181, 908, ink, 2.4, [4, 4])
    arrow(1251, 909, 1327, 909, wire, 3.5, 16)
    with G("insert"):
        socket(1555, 908)
        hand(1506, 908, 0, inserted=True)
        arrow(1516, 832, 1586, 832, blue, 4.3, 16)
c.showPage()
c.save()
svg.append("</svg>")
out.with_suffix(".svg").write_text("\n".join(svg), encoding="utf-8")
doc = pdfium.PdfDocument(str(out.with_suffix(".pdf")))
page = doc[0]
for scale, suffix in [(1, "_预览"), (3, "")]:
    im = page.render(scale=(scale - 0.00001) / k).to_pil()
    im.save(
        out.with_name("preview.png" if suffix else "cable.png"),
        dpi=(scale * 254, scale * 254),
    )
    print("preview.png" if suffix else "cable.png", im.size)
