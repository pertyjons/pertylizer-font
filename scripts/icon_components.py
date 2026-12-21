"""Reusable visual vocabulary on the 24-unit icon canvas.

Physical objects and filled transport symbols keep their own silhouettes.
These components apply to the related interface and signal-diagram families.
"""

from geometry import circle, line_segment, ring, rotate, stroke, stroke_rect, union


def navigation_arrow(degrees=0, double=False):
    path = "M3 12h18M8 7l-5 5 5 5M16 7l5 5-5 5" if double else "M12 21V3M7 8l5-5 5 5"
    return rotate(stroke(path, 2), degrees) if degrees else stroke(path, 2)


def chevron(degrees=0):
    # Center the stroke mass, rather than the sharp point, in the button.
    return rotate(stroke("M7 14.5l5-5 5 5", 2), degrees)


def magnifier():
    return union(ring(10, 10, 7.5, 2), line_segment(14.5, 14.5, 21, 21, 2.4))


def patch_node(x, y, width=6, height=6):
    return stroke_rect(x, y, width, height, 1.8, 1)


def socket(cx, cy):
    # 2-unit hole, retained at small sizes; smaller rings tend to become dots.
    return ring(cx, cy, 2.5, 1.5)


def status_mark(cx, cy, kind):
    if kind == "connected":
        return circle(cx, cy, 4)
    if kind == "offline":
        return stroke(f"M{cx - 3} {cy - 3}l6 6M{cx - 3} {cy + 3}l6-6", 2)
    if kind == "new":
        return stroke(f"M{cx} {cy - 4}v8M{cx - 4} {cy}h8", 2)
    raise ValueError(f"Unknown status marker: {kind}")


def agent_terminal():
    # Reserve a clear lower-right area for either status glyph.
    return stroke("M21 10V4H3v16h8M7 8l3 3-3 3", 2)


def midi_port(incoming):
    """Five DIN pins over the cable opening and a direction arrow."""
    arrow = stroke("M12 21.5V13M8.8 16.2L12 13L15.2 16.2", 1.9)
    return union(
        stroke("M4.2 18A9.9 9.9 0 1 1 19.8 18", 1.9),
        *(
            circle(x, y, 1.15)
            for x, y in [(6.4, 12), (8, 8), (12, 6.4), (16, 8), (17.6, 12)]
        ),
        arrow if incoming else rotate(arrow, 180, 12, 17.25),
    )


def track_action(add):
    """Shared track lanes with a lower-right action badge."""
    return union(
        stroke("M21 8V4H3V20H10M3 12H10M7 8H16M7 16H9"),
        status_mark(17.5, 16.5, "new") if add else stroke("M13.5 16.5H21.5"),
    )


def sample_loop(reverse):
    """Single direction playback between two sample boundaries."""
    arrow = stroke("M7 12H17M13 8L17 12L13 16", 2)
    return union(
        stroke("M3 5V19M21 5V19", 2),
        rotate(arrow, 180) if reverse else arrow,
    )


def octave_shift(up):
    arrow = stroke("M18 19V5M14.5 8.5L18 5L21.5 8.5", 2)
    return union(
        ring(7.3, 8.5, 4.2, 1.9),
        ring(7.3, 15.5, 4.7, 1.9),
        arrow if up else rotate(arrow, 180, 18, 12),
    )
