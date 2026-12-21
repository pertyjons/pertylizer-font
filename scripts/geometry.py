"""Filled vector geometry shared by the SVG and TrueType exporters.

Each primitive is a complete shape with explicit holes. Union combines shapes;
it never interprets an overlap between independent shapes as an XOR cutout.
"""

import math

import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path


def shape(d):
    """Read one legacy filled shape, including any intentional even-odd holes."""
    path = pathops.Path()
    parse_path(d, path.getPen())
    path.fillType = pathops.FillType.EVEN_ODD
    return pathops.simplify(path)


def union(*shapes):
    result = pathops.Path()
    for item in shapes:
        result = pathops.op(result, item, pathops.PathOp.UNION)
    return result


def subtract(outer, *holes):
    result = outer
    for hole in holes:
        result = pathops.op(result, hole, pathops.PathOp.DIFFERENCE)
    return result


def circle(cx, cy, r):
    if r <= 0:
        raise ValueError("Circle radius must be positive")
    c = 0.552284749831 * r
    return shape(
        f"M{cx} {cy - r} C{cx + c} {cy - r} {cx + r} {cy - c} {cx + r} {cy} "
        f"C{cx + r} {cy + c} {cx + c} {cy + r} {cx} {cy + r} "
        f"C{cx - c} {cy + r} {cx - r} {cy + c} {cx - r} {cy} "
        f"C{cx - r} {cy - c} {cx - c} {cy - r} {cx} {cy - r}Z"
    )


def ring(cx, cy, r, s=2.0):
    return subtract(circle(cx, cy, r), circle(cx, cy, r - s))


def rect(x, y, w, h, rx=0.0):
    if w <= 0 or h <= 0:
        raise ValueError("Rectangle dimensions must be positive")
    rx = max(0.0, min(rx, w / 2, h / 2))
    if rx == 0:
        return shape(f"M{x} {y}h{w}v{h}h{-w}Z")
    return shape(
        f"M{x + rx} {y}H{x + w - rx}Q{x + w} {y} {x + w} {y + rx}"
        f"V{y + h - rx}Q{x + w} {y + h} {x + w - rx} {y + h}"
        f"H{x + rx}Q{x} {y + h} {x} {y + h - rx}"
        f"V{y + rx}Q{x} {y} {x + rx} {y}Z"
    )


def stroke_rect(x, y, w, h, s=2.0, rx=0.0):
    return subtract(
        rect(x, y, w, h, rx), rect(x + s, y + s, w - 2 * s, h - 2 * s, max(0, rx - s))
    )


def stroke(d, width=2.0, rounded=True):
    """Expand a centerline into a closed filled contour with real joins."""
    path = pathops.Path()
    parse_path(d, path.getPen())
    path.stroke(
        width,
        pathops.LineCap.ROUND_CAP if rounded else pathops.LineCap.BUTT_CAP,
        pathops.LineJoin.ROUND_JOIN,
        4,
    )
    path.convertConicsToQuads(0.001)
    return pathops.simplify(path)


def polyline(points, width=2.0, rounded=True):
    return stroke("M" + "L".join(f"{x} {y}" for x, y in points), width, rounded)


def line_h(x, y, w, h=2.0):
    return rect(x, y - h / 2, w, h)


def line_v(x, y, h, w=2.0):
    return rect(x - w / 2, y, w, h)


def line_segment(x1, y1, x2, y2, s=2.0):
    return polyline([(x1, y1), (x2, y2)], s, rounded=False)


def sample_curve_ribbon(fn, x_start, x_end, steps=36, stroke=2.0):
    points = [
        (
            x_start + (x_end - x_start) * i / steps,
            fn(x_start + (x_end - x_start) * i / steps),
        )
        for i in range(steps + 1)
    ]
    return polyline(points, stroke)


def svg_path(path):
    pen = SVGPathPen(
        None,
        ntos=lambda value: f"{value:.4f}".rstrip("0").rstrip(".") if value else "0",
    )
    path.draw(pen)
    return pen.getCommands()


def rotate(path, degrees, cx=12, cy=12):
    angle = math.radians(degrees)
    c, s = math.cos(angle), math.sin(angle)
    return path.transform(c, s, -s, c, cx - c * cx + s * cy, cy - s * cx - c * cy)
