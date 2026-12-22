"""Regression checks for the topology and DAW semantics."""

import math
import unittest

from geometry import (
    circle,
    rect,
    ring,
    sample_curve_ribbon,
    stroke,
    subtract,
    union,
)
from icon_definitions import CODEPOINTS, ICONS, validate_registry
from verify_font import render, similar_pairs

ICONS_BY_NAME = {i["name"]: i for i in ICONS}


def topology(pixels, size, threshold=128):
    """Count 4-connected ink islands and enclosed background regions."""
    ink = {i for i, value in enumerate(pixels) if value >= threshold}
    counts = []
    for foreground in (True, False):
        remaining = ink.copy() if foreground else set(range(size * size)) - ink
        count = 0
        while remaining:
            seed = remaining.pop()
            todo = [seed]
            boundary = False
            while todo:
                i = todo.pop()
                x, y = i % size, i // size
                boundary |= x in (0, size - 1) or y in (0, size - 1)
                neighbors = []
                if x:
                    neighbors.append(i - 1)
                if x + 1 < size:
                    neighbors.append(i + 1)
                if y:
                    neighbors.append(i - size)
                if y + 1 < size:
                    neighbors.append(i + size)
                for neighbor in neighbors:
                    if neighbor in remaining:
                        remaining.remove(neighbor)
                        todo.append(neighbor)
            count += foreground or not boundary
        counts.append(count)
    return {"islands": counts[0], "holes": counts[1]}


class RegistryTests(unittest.TestCase):
    def test_remapping_existing_icons_fails(self):
        swapped = dict(CODEPOINTS, play=CODEPOINTS["record"], record=CODEPOINTS["play"])
        with self.assertRaisesRegex(ValueError, "original codepoint"):
            validate_registry(ICONS, swapped)

    def test_out_of_range_codepoints_fail(self):
        for value in ("0041", "DFFF", "F900", "10000"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "E000"):
                validate_registry(ICONS, dict(CODEPOINTS, amiga=value))

    def test_removing_an_alias_fails(self):
        changed = [
            dict(i, aliases=["CHICKEN_LIPS"]) if i["name"] == "commodore" else i
            for i in ICONS
        ]
        with self.assertRaisesRegex(ValueError, "missing aliases.*C64"):
            validate_registry(changed, CODEPOINTS)


class GeometryRegressionTests(unittest.TestCase):
    def test_similarity_screen_flags_near_matches_only(self):
        rasters = {
            "a": bytes([255] * 10 + [0] * 10),
            "b": bytes([0] + [255] * 10 + [0] * 9),
            "c": bytes([0] * 10 + [255] * 10),
        }
        self.assertEqual(list(similar_pairs(rasters)), [("a", "b", 0.9)])

    def test_all_canonical_icons_have_distinct_rasters_at_ui_size(self):
        rasters = {i["name"]: render(i["shape"].draw, 24) for i in ICONS}
        for icon in ICONS:
            for other in ICONS:
                if other["name"] != icon["name"]:
                    self.assertNotEqual(
                        rasters[icon["name"]],
                        rasters[other["name"]],
                        (icon["name"], other["name"]),
                    )

    def test_midi_ports_retain_five_pins_and_a_separate_arrow(self):
        for name in ("midi_in", "midi_out"):
            port = ICONS_BY_NAME[name]["shape"]
            for size in (16, 20, 24, 32):
                with self.subTest(name=name, size=size):
                    # Five pins, one port outline and one arrow.
                    self.assertEqual(
                        topology(render(port.draw, size), size)["islands"], 7
                    )

    def test_directional_pairs_point_the_right_way(self):
        for first, second, first_tip, second_tip in (
            ("midi_in", "midi_out", (9, 16), (9, 18.5)),
            ("loop_forward", "loop_reverse", (13, 8), (11, 8)),
            ("octave_up", "octave_down", (15, 8), (15, 16)),
        ):
            with self.subTest(pair=(first, second)):
                a, b = (ICONS_BY_NAME[name]["shape"] for name in (first, second))
                self.assertTrue(a.contains(first_tip))
                self.assertFalse(a.contains(second_tip))
                self.assertTrue(b.contains(second_tip))
                self.assertFalse(b.contains(first_tip))

    def test_quantize_arrows_point_toward_grid_lines(self):
        quantize = ICONS_BY_NAME["quantize"]["shape"]
        self.assertTrue(quantize.contains((8.4, 5)))
        self.assertFalse(quantize.contains((15.6, 5)))
        self.assertTrue(quantize.contains((15.6, 19)))
        self.assertFalse(quantize.contains((8.4, 19)))
        # Each block sits closer to the line that its arrow points toward.
        self.assertTrue(quantize.contains((9.8, 7.5)))
        self.assertFalse(quantize.contains((13.3, 7.5)))
        self.assertTrue(quantize.contains((14.2, 16.5)))
        self.assertFalse(quantize.contains((10.7, 16.5)))

    def test_stroked_arcs_stay_round(self):
        # Expanding strokes at canvas scale left this arc up to 0.24 units off.
        arc = stroke("M4 12A8 8 0 1 1 12 20", 2)
        for degrees in range(5, 266, 5):
            angle = math.radians(180 + degrees)
            for radius, inside in ((6.97, 0), (7.03, 1), (8.97, 1), (9.03, 0)):
                point = (12 + radius * math.cos(angle), 12 + radius * math.sin(angle))
                with self.subTest(degrees=degrees, radius=radius):
                    self.assertEqual(arc.contains(point), bool(inside))

    def test_curve_ribbons_have_smooth_peaks(self):
        # A coarse sample count must still follow the function between samples.
        ribbon = sample_curve_ribbon(lambda x: 12 - 5 * math.sin(x / 3), 3, 21, 12, 2)
        for i in range(181):
            x = 3 + i / 10
            self.assertTrue(ribbon.contains((x, 12 - 5 * math.sin(x / 3))))
        peak = 4.5 * math.pi / 3
        self.assertTrue(ribbon.contains((peak, 6.03)))
        self.assertFalse(ribbon.contains((peak, 5.97)))

    def test_curve_ribbons_stay_inside_the_function_domain(self):
        ribbon = sample_curve_ribbon(math.sqrt, 0, 16, 32, 1)
        self.assertTrue(ribbon.contains((9, 3)))
        self.assertGreater(ribbon.bounds[1], -0.6)

    def test_note_stems_end_flush_with_their_heads(self):
        for name, x, y in (
            ("note", 12, 17),
            ("note_double", 9.5, 18),
            ("note_double", 20.5, 16),
            ("dotted_note", 11.7, 16.5),
            ("legato", 9.15, 17.5),
            ("ghost_notes", 9.35, 16.5),
        ):
            with self.subTest(name=name):
                icon = ICONS_BY_NAME[name]["shape"]
                self.assertTrue(icon.contains((x - 0.1, y - 0.1)))
                self.assertFalse(icon.contains((x + 0.05, y - 0.1)))
                self.assertTrue(icon.contains((x - 0.1, y + 0.3)))

    def test_magnifier_is_connected_and_crossing_marker_stays_open(self):
        for size in (16, 20, 24, 32, 96):
            for name in ("search", "zero_crossing"):
                with self.subTest(name=name, size=size):
                    pixels = render(ICONS_BY_NAME[name]["shape"].draw, size)
                    self.assertEqual(topology(pixels, size), {"islands": 1, "holes": 1})

    def test_waveform_tools_keep_all_three_bars_separate(self):
        for name in ("sample_trim", "time_stretch"):
            for size in (16, 20, 24, 32):
                with self.subTest(name=name, size=size):
                    pixels = render(ICONS_BY_NAME[name]["shape"].draw, size)
                    self.assertEqual(topology(pixels, size)["islands"], 5)

    def test_success_circle_has_a_check_instead_of_a_radio_dot(self):
        check = ICONS_BY_NAME["check_circle"]["shape"]
        self.assertTrue(check.contains((10, 15)))
        self.assertTrue(check.contains((15, 10)))
        self.assertFalse(check.contains((12, 10)))
        self.assertTrue(
            ICONS_BY_NAME["checkbox_checked_circle"]["shape"].contains((12, 10))
        )

    def test_bypass_routes_around_the_effect(self):
        bypass = ICONS_BY_NAME["effect_bypass"]["shape"]
        self.assertTrue(bypass.contains((12, 3)))
        self.assertFalse(bypass.contains((12, 14)))
        self.assertTrue(ICONS_BY_NAME["effect_active"]["shape"].contains((12, 13.5)))

    def test_zoom_signs_remain_different(self):
        zoom_in = ICONS_BY_NAME["zoom_in"]["shape"]
        zoom_out = ICONS_BY_NAME["zoom_out"]["shape"]
        self.assertTrue(zoom_in.contains((10, 7)))
        self.assertFalse(zoom_out.contains((10, 7)))
        for icon in (zoom_in, zoom_out):
            self.assertTrue(icon.contains((7, 10)))

    def test_crossing_strokes_form_a_solid_join(self):
        cross = union(rect(4, 11, 16, 2), rect(11, 4, 2, 16))
        self.assertTrue(cross.contains((12, 12)))
        self.assertFalse(cross.contains((5, 5)))

    def test_union_preserves_a_ring_hole_and_an_inner_island(self):
        combined = union(ring(12, 12, 9, 2), circle(12, 12, 2))
        self.assertTrue(combined.contains((12, 12)))
        self.assertFalse(combined.contains((12, 7)))
        self.assertTrue(combined.contains((12, 3.5)))

    def test_ring_intersection_does_not_fill_the_entire_interior(self):
        combined = union(ring(12, 12, 9, 2), circle(12, 4, 2))
        self.assertTrue(combined.contains((12, 4)))
        self.assertFalse(combined.contains((12, 12)))

    def test_explicit_subtraction_removes_only_the_hole(self):
        cut = subtract(rect(3, 3, 18, 18), circle(12, 12, 3))
        self.assertFalse(cut.contains((12, 12)))
        self.assertTrue(cut.contains((4, 4)))

    def test_midi_connector_retains_five_pins_and_empty_center(self):
        midi = ICONS_BY_NAME["midi_din"]["shape"]
        self.assertFalse(midi.contains((12, 12)))
        for point in [(6.5, 12), (8.2, 8), (12, 6.5), (15.8, 8), (17.5, 12)]:
            self.assertTrue(midi.contains(point), point)

    def test_filter_peak_and_notch_have_opposite_polarities(self):
        band = ICONS_BY_NAME["filter_bandpass"]["shape"]
        notch = ICONS_BY_NAME["filter_notch"]["shape"]
        self.assertTrue(band.contains((12, 7)))
        self.assertFalse(band.contains((12, 17)))
        self.assertTrue(notch.contains((12, 17)))
        self.assertFalse(notch.contains((12, 7)))

    def test_envelope_handles_are_solid_and_connected(self):
        env = ICONS_BY_NAME["envelope"]["shape"]
        for point in [(7, 5), (12, 11), (16, 11), (14, 11)]:
            self.assertTrue(env.contains(point), point)

    def test_clock_is_a_ring_with_a_joined_hand(self):
        clock = ICONS_BY_NAME["speed"]["shape"]
        self.assertTrue(clock.contains((12, 12)))
        self.assertFalse(clock.contains((7, 12)))
        self.assertTrue(clock.contains((3.5, 12)))
        for value in clock.bounds:
            self.assertGreaterEqual(value, 1)
            self.assertLessEqual(value, 23)

    def test_euclidean_has_eight_steps_and_three_large_hits(self):
        rhythm = ICONS_BY_NAME["euclidean"]["shape"]
        for i in range(8):
            point = (
                12 + 8 * math.sin(i * math.pi / 4),
                12 - 8 * math.cos(i * math.pi / 4),
            )
            self.assertTrue(rhythm.contains(point))
            self.assertEqual(
                rhythm.contains((point[0] + 1.8, point[1])), i in (0, 3, 6)
            )

    def test_midi_connection_has_five_separate_pins(self):
        port = ICONS_BY_NAME["midi_connection"]["shape"]
        self.assertEqual(
            topology(render(port.draw, 96), 96), {"islands": 6, "holes": 1}
        )

    def test_small_processor_and_tool_openings_survive_rasterization(self):
        # These interiors carry meaning: two processor cells, a fader cap,
        # and the razor mounting slot must not turn into solid blobs.
        for name, holes in (
            ("fm_operator", 2),
            ("bbd_delay", 2),
            ("fader", 1),
            ("tool_razor", 1),
        ):
            for size in (16, 20, 24, 32):
                with self.subTest(name=name, size=size):
                    pixels = render(ICONS_BY_NAME[name]["shape"].draw, size)
                    self.assertEqual(topology(pixels, size)["holes"], holes)

    def test_register_and_routing_keep_their_openings_at_16px(self):
        for name in ("turing_machine", "routing_internal"):
            with self.subTest(name=name):
                pixels = render(ICONS_BY_NAME[name]["shape"].draw, 16)
                self.assertEqual(topology(pixels, 16)["holes"], 3)

    def test_semantic_and_topology_invariants(self):
        # Stereo keeps both rings and the central overlap lens open at 16 px.
        stereo_px = render(ICONS_BY_NAME["stereo"]["shape"].draw, 16)
        self.assertEqual(topology(stereo_px, 16)["holes"], 3)

        # Reverb tails decay from left (tall) to right (short).
        reverb = ICONS_BY_NAME["reverb"]["shape"]
        self.assertTrue(reverb.contains((7, 8)))
        self.assertFalse(reverb.contains((17, 8)))
        self.assertTrue(reverb.contains((17, 16)))

        # Expander has a 1:1 diagonal above threshold (different from compressor).
        expander = ICONS_BY_NAME["expander"]["shape"]
        self.assertTrue(expander.contains((18, 5)))
        self.assertTrue(expander.contains((4.5, 12)))

        # Clipboard keeps clear white space between its bottom text bar and frame.
        clipboard = ICONS_BY_NAME["clipboard"]["shape"]
        self.assertFalse(clipboard.contains((10, 18.2)))

        # Mute active is solid around the M cutout, matching solo/solo_active.
        mute = ICONS_BY_NAME["mute"]["shape"]
        mute_active = ICONS_BY_NAME["mute_active"]["shape"]
        self.assertFalse(mute.contains((5.5, 5.5)))
        self.assertTrue(mute_active.contains((5.5, 5.5)))
        self.assertFalse(mute_active.contains((8, 12)))

        # Shelf filters mirror boost sides cleanly.
        low_shelf = ICONS_BY_NAME["filter_low_shelf"]["shape"]
        high_shelf = ICONS_BY_NAME["filter_high_shelf"]["shape"]
        self.assertTrue(low_shelf.contains((5, 6.5)))
        self.assertFalse(high_shelf.contains((5, 6.5)))
        self.assertTrue(high_shelf.contains((19, 6.5)))
        self.assertFalse(low_shelf.contains((19, 6.5)))

        # Fade-in and fade-out handles occupy opposite top corners.
        fade_in = ICONS_BY_NAME["fade_in"]["shape"]
        fade_out = ICONS_BY_NAME["fade_out"]["shape"]
        self.assertTrue(fade_in.contains((20, 5)))
        self.assertFalse(fade_in.contains((4, 5)))
        self.assertTrue(fade_out.contains((4, 5)))
        self.assertFalse(fade_out.contains((20, 5)))

        # Patch cable is now a dedicated catenary symbol distinct from routing.
        patch_cable = ICONS_BY_NAME["patch_cable"]["shape"]
        self.assertTrue(patch_cable.contains((12, 18)))
        self.assertFalse(ICONS_BY_NAME["routing"]["shape"].contains((12, 18)))

        # True peak arches clearly above its 0 dBFS ceiling rail.
        true_peak = ICONS_BY_NAME["true_peak"]["shape"]
        self.assertTrue(true_peak.contains((12, 4)))
        self.assertTrue(true_peak.contains((4, 8)))
        self.assertFalse(true_peak.contains((12, 8)))

        # Voice count keeps its open idle voice slot uncollapsed at 16 px.
        voice_px = render(ICONS_BY_NAME["voice_count"]["shape"].draw, 16)
        self.assertEqual(topology(voice_px, 16)["holes"], 1)

        # Phrase navigation, loop bounds, and pre/post fader are mirrored pairs.
        self.assertTrue(ICONS_BY_NAME["previous_phrase"]["shape"].contains((4, 6)))
        self.assertFalse(ICONS_BY_NAME["next_phrase"]["shape"].contains((4, 6)))
        self.assertTrue(ICONS_BY_NAME["next_phrase"]["shape"].contains((20, 6)))
        self.assertFalse(ICONS_BY_NAME["previous_phrase"]["shape"].contains((20, 6)))
        self.assertTrue(ICONS_BY_NAME["loop_start"]["shape"].contains((4.5, 12)))
        self.assertFalse(ICONS_BY_NAME["loop_end"]["shape"].contains((4.5, 12)))
        self.assertTrue(ICONS_BY_NAME["pre_fader"]["shape"].contains((17.5, 12)))
        self.assertTrue(ICONS_BY_NAME["post_fader"]["shape"].contains((6.5, 12)))


if __name__ == "__main__":
    unittest.main()
