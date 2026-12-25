"""
Pertylizer Font icon definitions:
- 24x24 viewBox
- Primarily 2px strokes with optical adjustments for small details
- Explicit filled primitives, expanded centerlines and intentional holes
- Explicit unions and holes, shared by both exporters
"""

import json
import math
import re
from pathlib import Path

from geometry import (
    circle,
    ellipse,
    line_h,
    line_segment,
    line_v,
    polyline,
    rect,
    ring,
    rotate,
    sample_curve_ribbon,
    shape,
    stroke,
    stroke_rect,
    subtract,
    svg_path,
    union,
)
from icon_components import (
    agent_terminal,
    chevron,
    magnifier,
    midi_port,
    navigation_arrow,
    octave_shift,
    patch_node,
    sample_loop,
    socket,
    status_mark,
    track_action,
)

# ==============================================================================
# ICON DEFINITIONS
# ==============================================================================


def density_rows(spacing):
    # 88 font units keep the horizontal edges aligned in both exports.
    return union(
        *(stroke(f"M3 {y}H21", 2.0625) for y in (12 - spacing, 12, 12 + spacing))
    )


ICONS = [
    # --------------------------------------------------------------------------
    # 1. Synthesis & Sound Generators
    # --------------------------------------------------------------------------
    {
        "name": "oscillator",
        "category": "Synthesis & Generators",
        "aliases": ["MUSIC_2"],
        "description": "Analog oscillator circular module badge with centered sine wave",
        "shape": union(
            ring(12, 12, 9.5, 2.0),
            sample_curve_ribbon(
                lambda x: 12 - 4.2 * math.sin((x - 6) / 12 * 2 * math.pi),
                6.5,
                17.5,
                24,
                2.0,
            ),
        ),
    },
    {
        "name": "math_oscillator",
        "category": "Synthesis & Generators",
        "aliases": ["FUNCTION"],
        "description": "Mathematical function oscillator f",
        "shape": (stroke("M8 20L11 6Q11.5 3 15 4M6 10H15", 2.2)),
    },
    {
        "name": "sub_oscillator",
        "category": "Synthesis & Generators",
        "aliases": ["VOLUME_DOWN"],
        "description": "Sub-oscillator with low bass sine wave and sub-octave '-1' badge",
        "shape": (
            union(
                sample_curve_ribbon(
                    lambda x: 7.5 - 3.8 * math.sin((x - 3) / 18 * 2 * math.pi),
                    3,
                    21,
                    32,
                    2.0,
                ),
                line_h(6.5, 17.5, 5.0, 2.0),
                line_v(16.0, 14.0, 7.0, 2.0),
                stroke("M13.8 15.8L16.0 14.2", 1.9),
            )
        ),
    },
    {
        "name": "noise",
        "category": "Synthesis & Generators",
        "aliases": ["SIGNAL_WIFI"],
        "description": "Noise generator with irregular amplitude bursts",
        "shape": (
            union(
                *(
                    line_v(x, 12 - h / 2, h)
                    for x, h in [
                        (3, 4),
                        (6.6, 11),
                        (10.2, 7),
                        (13.8, 16),
                        (17.4, 9),
                        (21, 5),
                    ]
                )
            )
        ),
    },
    {
        "name": "wavetable",
        "category": "Synthesis & Generators",
        "aliases": ["BAR_CHART"],
        "description": "Wavetable oscillator with sine, triangle and pulse waveform frames",
        "shape": (
            union(
                stroke("M3 6Q7 1 12 6T21 6", 2),
                polyline([(3, 13), (7.5, 9.5), (16.5, 15), (21, 11.5)], 2),
                stroke("M3 21V18H12V21H21V18", 2),
            )
        ),
    },
    {
        "name": "additive",
        "category": "Synthesis & Generators",
        "aliases": ["MUSIC"],
        "description": "Additive synthesis harmonic partials",
        "shape": (
            union(
                rect(3, 5, 2, 14),
                rect(7, 9, 2, 10),
                rect(11, 7, 2, 12),
                rect(15, 12, 2, 7),
                rect(19, 14, 2, 5),
                rect(2, 19, 20, 2),
            )
        ),
    },
    {
        "name": "sampler",
        "category": "Synthesis & Generators",
        "aliases": ["SAMPLE"],
        "description": "Sample waveform with a distinct right-hand slice boundary",
        "shape": union(
            stroke_rect(2, 4, 20, 16, 2, 2),
            line_v(6.7, 10, 4, 1.8),
            line_v(10, 7, 10, 1.8),
            line_v(13.3, 9, 6, 1.8),
            line_v(17.4, 6, 12, 1.8),
        ),
    },
    {
        "name": "granular",
        "category": "Synthesis & Generators",
        "aliases": ["RHYTHM"],
        "description": "Granular cloud with central emitter and 6 radiating grain dots",
        "shape": (
            union(
                circle(12, 12, 2.8),
                circle(12, 4, 1.8),
                circle(12, 20, 1.8),
                circle(5.1, 8, 1.8),
                circle(18.9, 8, 1.8),
                circle(5.1, 16, 1.8),
                circle(18.9, 16, 1.8),
            )
        ),
    },
    {
        "name": "fractal_osc",
        "category": "Synthesis & Generators",
        "aliases": ["SEEDLING"],
        "description": "Recursive branching oscillator with two levels of subdivision",
        "shape": (
            union(
                stroke(
                    "M12 21V12L6 8V4M12 12L18 8V4M6 8L3 6M18 8L21 6M6 4L4 2M6 4L8 2M18 4L16 2M18 4L20 2",
                    1.8,
                )
            )
        ),
    },
    {
        "name": "audio_input",
        "category": "Synthesis & Generators",
        "aliases": ["MIC"],
        "description": "Live audio line input / studio microphone",
        "shape": (
            union(
                rect(9, 2, 6, 10, 3.0),
                shape(
                    "M5 9c0 3.53 2.61 6.43 6 6.92V19H8v2h8v-2h-3v-3.08c3.39-.49 6-3.39 6-6.92h-2c0 2.76-2.24 5-5 5s-5-2.24-5-5H5z"
                ),
            )
        ),
    },
    {
        "name": "fm_operator",
        "category": "Synthesis & Generators",
        "aliases": ["FM_SYNTH"],
        "description": "FM modulator feeding a carrier through a downward signal arrow",
        "shape": union(
            stroke_rect(2, 2, 8, 8, 2, 1),
            stroke_rect(14, 14, 8, 8, 2, 1),
            stroke("M10 6H18V9", 2),
            shape("M15 9L18 12L21 9Z"),
        ),
    },
    {
        "name": "physical_modeling",
        "category": "Synthesis & Generators",
        "aliases": ["RESONATOR"],
        "description": "Physical modeling: vibrating string anchored between two fixed bridge blocks",
        "shape": union(
            rect(2, 7, 2.5, 10, 0.6),
            rect(19.5, 7, 2.5, 10, 0.6),
            stroke("M4 12C8 -5 16 29 20 12", 2),
        ),
    },
    {
        "name": "mechanical_noise",
        "category": "Synthesis & Generators",
        "aliases": ["WRENCH", "GEAR_NOISE"],
        "description": "Mechanical excitation gear with a noise trace",
        "shape": (
            union(
                ring(12, 12, 7, 2),
                *(rotate(rect(10.5, 2, 3, 4), a) for a in range(0, 360, 45)),
                polyline([(8.5, 12), (10.5, 10), (13, 14), (15.5, 12)], 1.8),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 2. Waveforms & LFO Shapes
    # --------------------------------------------------------------------------
    {
        "name": "wave_sine",
        "category": "Waveforms",
        "aliases": ["SINE"],
        "description": "Pure mathematical sine wave curve",
        "shape": sample_curve_ribbon(
            lambda x: 12 - 6.5 * math.sin((x - 3) / 18 * 2 * math.pi), 3, 21, 36, 2.0
        ),
    },
    {
        "name": "wave_saw",
        "category": "Waveforms",
        "aliases": ["SAWTOOTH"],
        "description": "Two-cycle sawtooth waveform",
        "shape": (polyline([(3, 18), (12, 6), (12, 18), (21, 6), (21, 18)], 2)),
    },
    {
        "name": "wave_square",
        "category": "Waveforms",
        "aliases": ["SQUARE"],
        "description": "Square wave with equal high and low intervals",
        "shape": (polyline([(3, 17), (3, 7), (12, 7), (12, 17), (21, 17), (21, 7)], 2)),
    },
    {
        "name": "wave_triangle",
        "category": "Waveforms",
        "aliases": ["TRIANGLE"],
        "description": "Triangle waveform",
        "shape": (polyline([(3, 12), (7.5, 6), (16.5, 18), (21, 12)], 2)),
    },
    {
        "name": "wave_pulse",
        "category": "Waveforms",
        "aliases": ["PULSE_WAVE"],
        "description": "Narrow duty-cycle pulse waveform",
        "shape": stroke("M3 17H8V7H13V17H21", 2),
    },
    {
        "name": "wave_noise",
        "category": "Waveforms",
        "aliases": ["RANDOM_WAVE"],
        "description": "Irregular noise waveform",
        "shape": (
            polyline(
                [
                    (3, 12),
                    (5.5, 7),
                    (8.5, 17),
                    (11.5, 5),
                    (14.5, 19),
                    (18, 9),
                    (21, 12),
                ],
                2,
            )
        ),
    },
    {
        "name": "wave_sync",
        "category": "Waveforms",
        "aliases": ["HARD_SYNC"],
        "description": "Hard-sync sawtooth with a mid-cycle phase reset and downward sync chevron",
        "shape": (
            union(
                polyline(
                    [
                        (2.5, 18.5),
                        (10.5, 6.5),
                        (10.5, 18.5),
                        (15.5, 11.0),
                        (15.5, 18.5),
                        (21.5, 9.5),
                    ],
                    2.0,
                ),
                stroke("M13.2 4.0L15.5 6.8L17.8 4.0", 1.9),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 3. Filters & Equalizers
    # --------------------------------------------------------------------------
    {
        "name": "filter",
        "category": "Filters & EQ",
        "aliases": ["VCF"],
        "description": "Filter funnel with a tapered inlet and narrow outlet",
        "shape": stroke("M3 4H21L14 12V21L10 18V12Z", 2),
    },
    {
        "name": "filter_lowpass",
        "category": "Filters & EQ",
        "aliases": ["LOWPASS"],
        "description": "Lowpass filter response with a cutoff handle",
        "shape": union(
            stroke("M3 6H11Q17 6 21 16", 2), circle(11, 6, 2.3), line_h(2, 20, 20, 1.8)
        ),
    },
    {
        "name": "filter_highpass",
        "category": "Filters & EQ",
        "aliases": ["HIGHPASS"],
        "description": "Highpass filter low-cut roll-off response",
        "shape": union(
            stroke("M3 16Q7 6 13 6H21", 2), circle(13, 6, 2.3), line_h(2, 20, 20, 1.8)
        ),
    },
    {
        "name": "filter_bandpass",
        "category": "Filters & EQ",
        "aliases": ["BANDPASS"],
        "description": "Bandpass response with a centered passband peak",
        "shape": union(
            stroke("M3 16C8 16 8 5.5 12 5.5S16 16 21 16", 2),
            circle(12, 5.5, 2.2),
            line_h(2, 20, 20, 1.8),
        ),
    },
    {
        "name": "filter_notch",
        "category": "Filters & EQ",
        "aliases": ["NOTCH"],
        "description": "Band-reject response with a centered attenuation notch",
        "shape": union(
            stroke("M3 5.5C9 5.5 8.5 15 12 15S15 5.5 21 5.5", 2),
            circle(12, 15, 2.2),
            line_h(2, 20, 20, 1.8),
        ),
    },
    {
        "name": "filter_comb",
        "category": "Filters & EQ",
        "aliases": ["COMB"],
        "description": "Comb filter frequency response with three periodic resonant lobes",
        "shape": union(
            stroke("M3 16C4 1 8 1 9 16C10 1 14 1 15 16C16 1 20 1 21 16", 2),
            line_h(2, 20, 20, 1.8),
        ),
    },
    {
        "name": "filter_ladder",
        "category": "Filters & EQ",
        "aliases": ["LADDER"],
        "description": "Four-pole ladder filter",
        "shape": (
            union(
                line_v(5, 2, 20, 2.0),
                line_v(19, 2, 20, 2.0),
                rect(6, 4.5, 12, 1.8),
                rect(6, 9.0, 12, 1.8),
                rect(6, 13.5, 12, 1.8),
                rect(6, 18.0, 12, 1.8),
            )
        ),
    },
    {
        "name": "eq",
        "category": "Filters & EQ",
        "aliases": ["EQUALIZER_2"],
        "description": "Parametric equalizer curve with two band handles",
        "shape": union(
            stroke(
                "M3 10.5C4.5 7 6 5.5 7.5 5.5C11 5.5 13 15.5 16.5 15.5C18 15.5 19.5 14 21 10.5",
                2,
            ),
            circle(7.5, 5.5, 2.2),
            circle(16.5, 15.5, 2.2),
            line_h(2, 20.5, 20, 1.8),
        ),
    },
    {
        "name": "eq_band",
        "category": "Filters & EQ",
        "aliases": ["BELL_CURVE"],
        "description": "Single parametric EQ bell curve with interactive node",
        "shape": (
            union(
                sample_curve_ribbon(
                    lambda x: 17 - 9.5 * math.exp(-0.5 * math.pow((x - 12) / 3.0, 2)),
                    3,
                    21,
                    32,
                    2.0,
                ),
                circle(12, 7.5, 3.0),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 4. Dynamics & Level Shaping
    # --------------------------------------------------------------------------
    {
        "name": "compressor",
        "category": "Dynamics & Level Shaping",
        "aliases": ["DASHBOARD"],
        "description": "Compression transfer curve and downward gain-reduction arrow",
        "shape": union(
            polyline([(3, 19), (11, 11), (21, 8)], 2),
            circle(11, 11, 2.2),
            stroke("M16 2.5V4.5", 1.8),
            shape("M13.5 4.5L16 7L18.5 4.5Z"),
            rect(2, 21, 20, 1.8),
        ),
    },
    {
        "name": "limiter",
        "category": "Dynamics & Level Shaping",
        "aliases": ["BRICKWALL", "LIMIT"],
        "description": "Limiter transfer curve with a flat output ceiling",
        "shape": (
            union(
                polyline([(3, 19), (13, 9), (21, 9)], 2),
                line_h(3, 4, 18),
                circle(13, 9, 2),
            )
        ),
    },
    {
        "name": "gate",
        "category": "Dynamics & Level Shaping",
        "aliases": ["NOISE_GATE"],
        "description": "Noise gate transfer curve with a sharp threshold step and handle",
        "shape": (
            union(
                polyline([(3, 17.5), (10.5, 17.5), (10.5, 11.5), (19.5, 2.5)], 2.0),
                circle(10.5, 11.5, 2.2),
                rect(2, 21, 20, 1.8),
            )
        ),
    },
    {
        "name": "expander",
        "category": "Dynamics & Level Shaping",
        "aliases": ["DYNAMIC_EXPANDER"],
        "description": "Downward expander with a 1:1 slope above threshold and steeper attenuation below",
        "shape": (
            union(
                polyline([(8, 19), (12, 11), (20, 3)], 2.0),
                circle(12, 11, 2.2),
                stroke("M4.5 9.5V14.2", 1.8),
                shape("M2.2 12.8L4.5 15.6L6.8 12.8Z"),
                rect(2, 21, 20, 1.8),
            )
        ),
    },
    {
        "name": "clipper",
        "category": "Dynamics & Level Shaping",
        "aliases": ["SATURATION_CLIP"],
        "description": "Clipped waveform with flattened peaks and clipping rails",
        "shape": (
            union(
                polyline([(3, 12), (6, 7), (9, 7), (15, 17), (18, 17), (21, 12)], 2),
                line_h(3, 3, 18, 1.8),
                line_h(3, 21, 18, 1.8),
            )
        ),
    },
    {
        "name": "amplifier",
        "category": "Dynamics & Level Shaping",
        "aliases": ["VOLUME_UP", "VCA"],
        "description": "VCA amplifier gain stage / speaker volume",
        "shape": (
            shape(
                "M3 9v6h4l5 5V4L7 9H3zm7 7.2L7.8 14H5v-4h2.8L10 7.8v8.4z M16.5 12c0-1.8-1-3.3-2.5-4v8c1.5-.7 2.5-2.2 2.5-4z M14 3.2v2.1c2.9.9 5 3.5 5 6.7s-2.1 5.8-5 6.7v2.1c4-.9 7-4.5 7-8.8s-3-7.9-7-8.8z"
            )
        ),
    },
    {
        "name": "transient_shaper",
        "category": "Dynamics & Level Shaping",
        "aliases": ["TRANSIENT"],
        "description": "Fast attack transient spike with sustain envelope",
        "shape": union(stroke("M3 19H6L9 4C10 14 14 17 21 17", 2), circle(9, 4, 2.2)),
    },
    {
        "name": "de_esser",
        "category": "Dynamics & Level Shaping",
        "aliases": ["SIBILANCE"],
        "description": "De-esser with a clear S between attenuation rails",
        "shape": (
            union(
                stroke(
                    "M15 7H10Q8 7 8 9.5Q8 12 10 12H14Q16 12 16 14.5Q16 17 14 17H9", 2
                ),
                line_h(5, 3, 14),
                line_h(5, 21, 14),
            )
        ),
    },
    {
        "name": "mid_side",
        "category": "Dynamics & Level Shaping",
        "aliases": ["MS_MATRIX"],
        "description": "Mid-Side: central mono signal and two side fields",
        "shape": (
            union(line_v(12, 3, 18, 2.5), stroke("M7 6Q2 12 7 18M17 6Q22 12 17 18", 2))
        ),
    },
    # --------------------------------------------------------------------------
    # 5. Modulation & Control
    # --------------------------------------------------------------------------
    {
        "name": "lfo",
        "category": "Modulation & Logic",
        "aliases": ["PULSE", "MODULATOR"],
        "description": "Low frequency oscillator with non-intersecting modulation arrows",
        "shape": (
            union(
                sample_curve_ribbon(
                    lambda x: 12 - 4.5 * math.sin((x - 3) / 18 * 2 * math.pi),
                    3,
                    21,
                    28,
                    2.0,
                ),
                shape(
                    "M14 3h5v5l-1.8-1.8-2.5 2.5-1.4-1.4 2.5-2.5L14 3z M10 21H5v-5l1.8 1.8 2.5-2.5 1.4 1.4-2.5 2.5L10 21z"
                ),
            )
        ),
    },
    {
        "name": "envelope",
        "category": "Modulation & Logic",
        "aliases": ["LINE_CHART", "ADSR"],
        "description": "ADSR attack, decay, sustain and release with three handles",
        "shape": (
            union(
                polyline([(3, 19), (7, 5), (12, 11), (16, 11), (21, 19)], 2),
                circle(7, 5, 2),
                circle(12, 11, 2),
                circle(16, 11, 2),
                line_h(2, 22, 20, 1.5),
            )
        ),
    },
    {
        "name": "envelope_follower",
        "category": "Modulation & Logic",
        "aliases": ["FOLLOWER"],
        "description": "Amplitude envelope following the peaks of an audio signal",
        "shape": (
            union(
                stroke("M3 9Q8 1 12 5T21 9", 2),
                polyline(
                    [(3, 19), (6, 10), (9, 19), (12, 8), (15, 19), (18, 12), (21, 19)],
                    1.8,
                ),
            )
        ),
    },
    {
        "name": "mseg",
        "category": "Modulation & Logic",
        "aliases": ["NODE_TREE", "MOD_ENVELOPE"],
        "description": "Multi-segment envelope with curved segments and breakpoint handles",
        "shape": (
            union(
                stroke("M3 19L7 6Q9 6 12 15Q15 15 17 6L21 19", 2),
                circle(7, 6, 2.2),
                circle(12, 15, 2.2),
                circle(17, 6, 2.2),
                line_h(2, 22, 20, 1.5),
            )
        ),
    },
    {
        "name": "mod_matrix",
        "category": "Modulation & Logic",
        "aliases": ["PATCH_MATRIX"],
        "description": "Modulation crosspoint matrix with two selected row-column connections",
        "shape": (
            union(
                stroke("M3 7H21M3 17H21M7 3V21M17 3V21", 1.8),
                circle(7, 7, 3),
                circle(17, 17, 3),
            )
        ),
    },
    {
        "name": "sample_and_hold",
        "category": "Modulation & Logic",
        "aliases": ["SH_MODULATOR"],
        "description": "Sample-and-hold voltage levels",
        "shape": (
            polyline(
                [
                    (3, 17),
                    (7, 17),
                    (7, 10),
                    (12, 10),
                    (12, 6),
                    (17, 6),
                    (17, 15),
                    (21, 15),
                ],
                2,
            )
        ),
    },
    {
        "name": "ring_mod",
        "category": "Modulation & Logic",
        "aliases": ["SWAP", "FOUR_QUADRANT"],
        "description": "Ring modulation multiplier with left and right signal connections",
        "shape": union(
            ring(12, 12, 7.5, 2),
            stroke("M9 9l6 6M9 15l6-6", 2),
            line_h(2, 12, 3.5),
            line_h(18.5, 12, 3.5),
        ),
    },
    {
        "name": "kinetic_modulator",
        "category": "Modulation & Logic",
        "aliases": ["SPEED_UP", "PHYSICS_MOD"],
        "description": "Ball bouncing along a decaying path above the floor",
        "shape": union(
            stroke("M3 4Q7 7 8 17Q10.5 7.5 14.5 8.5"),
            circle(17.5, 10.5, 3.5),
            line_h(2, 20, 20),
        ),
    },
    {
        "name": "euclidean",
        "category": "Modulation & Logic",
        "aliases": ["RECORD_CIRCLE", "EUCLIDEAN_RHYTHM"],
        "description": "Eight-step Euclidean rhythm with three evenly distributed hits",
        "shape": (
            union(
                *(
                    circle(
                        12 + 8 * math.sin(i * math.pi / 4),
                        12 - 8 * math.cos(i * math.pi / 4),
                        2.4 if i in (0, 3, 6) else 1.2,
                    )
                    for i in range(8)
                )
            )
        ),
    },
    {
        "name": "random_gates",
        "category": "Modulation & Logic",
        "aliases": ["MAGIC", "BERNOULLI"],
        "description": "Stochastic random gate trigger dice",
        "shape": (
            union(
                stroke_rect(3, 3, 18, 18, 2.0, 3.0),
                circle(8, 8, 2.0),
                circle(16, 8, 2.0),
                circle(12, 12, 2.0),
                circle(8, 16, 2.0),
                circle(16, 16, 2.0),
            )
        ),
    },
    {
        "name": "frequency_shifter",
        "category": "Modulation & Logic",
        "aliases": ["SHUFFLE", "BODE_SHIFTER"],
        "description": "Bode frequency shifter up/down arrows with center carrier",
        "shape": (
            union(
                shape(
                    "M6 4l3.5 3.5h-2.5V14H5V7.5H2.5L6 4z M18 20l-3.5-3.5h2.5V10H19v6.5h2.5L18 20z"
                ),
                circle(12, 12, 2.5),
            )
        ),
    },
    {
        "name": "turing_machine",
        "category": "Modulation & Logic",
        "aliases": ["SHIFT_REGISTER"],
        "description": "Three-cell shift register with a feedback loop",
        "shape": union(
            *(stroke_rect(x, 12, 6, 9, 1.5, 1) for x in (2, 9, 16)),
            stroke("M5 8.5V3H19V7.5M3 6.5L5 8.5L7 6.5", 1.8),
        ),
    },
    {
        "name": "keyboard_panner",
        "category": "Modulation & Logic",
        "aliases": ["KEY_PAN"],
        "description": "Keyboard tracking with stereo pan arrows",
        "shape": (
            union(
                stroke_rect(3, 9, 18, 12, 1.8, 1),
                rect(8, 9, 2.5, 6),
                rect(13.5, 9, 2.5, 6),
                line_v(9.25, 15, 5, 1.5),
                line_v(14.75, 15, 5, 1.5),
                shape("M2 4L5 1V3H19V1L22 4L19 7V5H5V7Z"),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 6. Audio Effects & Processors
    # --------------------------------------------------------------------------
    {
        "name": "delay",
        "category": "Audio Effects",
        "aliases": ["ECHO", "ECHO_DELAY"],
        "description": "Stereo delay repeats decaying into distance",
        "shape": (
            union(
                circle(6, 12, 3.5),
                shape(
                    "M11 6.5c3 0 5.5 2.5 5.5 5.5s-2.5 5.5-5.5 5.5v-2c2 0 3.5-1.5 3.5-3.5s-1.5-3.5-3.5-3.5v-2z M11 2.5c5.2 0 9.5 4.3 9.5 9.5s-4.3 9.5-9.5 9.5v-2c4.1 0 7.5-3.4 7.5-7.5S15.1 4.5 11 4.5v-2z"
                ),
            )
        ),
    },
    {
        "name": "bbd_delay",
        "category": "Audio Effects",
        "aliases": ["DISC", "ANALOG_DELAY"],
        "description": "Bucket-brigade delay: two serial storage stages and a shared clock",
        "shape": (
            union(
                stroke_rect(2, 10, 8, 11, 2, 1),
                stroke_rect(14, 10, 8, 11, 2, 1),
                line_h(10, 15.5, 4, 2),
                stroke("M6 7V3H18V7", 2),
            )
        ),
    },
    {
        "name": "reverb",
        "category": "Audio Effects",
        "aliases": ["SURROUND_SOUND"],
        "description": "Room reverberation with decaying reflection tails from left to right",
        "shape": (
            union(
                stroke("M3 20V4H21V20", 2),
                line_v(7, 7, 12, 2),
                line_v(12, 10, 9, 2),
                line_v(17, 13, 6, 2),
            )
        ),
    },
    {
        "name": "shimmer_reverb",
        "category": "Audio Effects",
        "aliases": ["SPARKLING", "SHIMMER"],
        "description": "Shimmer reverb with octave-up sparkle stars",
        "shape": (
            union(
                shape(
                    "M7 2l1.2 2.5L10.7 5.7l-2.5 1.2L7 9.4l-1.2-2.5L3.3 5.7l2.5-1.2L7 2z M17 3l1 2 2 1-2 1-1 2-1-2-2-1 2-1 1-2z"
                ),
                sample_curve_ribbon(
                    lambda x: 15 - 3 * math.sin((x - 3) / 18 * 2 * math.pi),
                    3,
                    21,
                    28,
                    2.0,
                ),
                rect(2, 20, 20, 2),
            )
        ),
    },
    {
        "name": "reverse_gate_reverb",
        "category": "Audio Effects",
        "aliases": ["GATED_REVERB"],
        "description": "Reverse audio swell abruptly cut by a brickwall gate",
        "shape": (
            union(
                rect(17, 3, 3, 18),
                sample_curve_ribbon(
                    lambda x: 19 - 14 * math.pow((x - 3) / 13.0, 2), 3, 16, 24, 2.0
                ),
                rect(2, 20, 16, 2),
            )
        ),
    },
    {
        "name": "chorus",
        "category": "Audio Effects",
        "aliases": ["ENSEMBLE", "DETUNE"],
        "description": "Chorus with three detuned voices",
        "shape": (
            union(
                sample_curve_ribbon(
                    lambda x: 6 - 2.5 * math.sin((x - 3) / 18 * 2 * math.pi),
                    3,
                    21,
                    24,
                    1.8,
                ),
                sample_curve_ribbon(
                    lambda x: 12 - 2.5 * math.sin((x - 3) / 18 * 2 * math.pi + 1.0),
                    3,
                    21,
                    24,
                    1.8,
                ),
                sample_curve_ribbon(
                    lambda x: 18 - 2.5 * math.sin((x - 3) / 18 * 2 * math.pi + 2.0),
                    3,
                    21,
                    24,
                    1.8,
                ),
            )
        ),
    },
    {
        "name": "flanger",
        "category": "Audio Effects",
        "aliases": ["TORNADO", "JET_FLANGER"],
        "description": "Flanger: two broad comb-response notches beneath a sweep arrow",
        "shape": (
            union(
                stroke(
                    "M3 10Q5 10 6 17Q7.5 24 9 14Q12 5 15 14Q16.5 24 18 17Q19 10 21 10",
                    2,
                ),
                stroke("M7 4H17M14 2L17 4L14 6", 1.8),
            )
        ),
    },
    {
        "name": "phaser",
        "category": "Audio Effects",
        "aliases": ["LOOP_LEFT", "PHASE_SHIFTER"],
        "description": "Phaser with two rotating all-pass stage arrows around a phase center",
        "shape": (
            union(
                stroke("M4.5 11A7.5 7.5 0 0 1 17 6.5M19.5 13A7.5 7.5 0 0 1 7 17.5", 2),
                shape("M18.8 3.2L19.6 9.4L13.4 8.2Z"),
                shape("M5.2 20.8L4.4 14.6L10.6 15.8Z"),
                circle(12, 12, 2.4),
            )
        ),
    },
    {
        "name": "tremolo",
        "category": "Audio Effects",
        "aliases": ["AM_MOD"],
        "description": "Amplitude modulation tremolo wave envelope",
        "shape": sample_curve_ribbon(
            lambda x: (
                12
                - (2.0 + 4.5 * math.sin((x - 3) / 18 * math.pi))
                * math.sin((x - 3) / 18 * 4 * math.pi)
            ),
            3,
            21,
            40,
            2.0,
        ),
    },
    {
        "name": "distortion",
        "category": "Audio Effects",
        "aliases": ["FIRE", "DRIVE", "OVERDRIVE"],
        "description": "Harmonic distortion flame with a clear inner flame cutout",
        "shape": subtract(
            shape(
                "M13 2C13 6 8 7 7 11C5 10 5 8 5 8C2 15 5 22 12 22C18 22 22 16 19 10C18 8 16 7 16 5C15 7 14 8 13 9C14 6 15 4 13 2Z"
            ),
            shape("M12 11C12 14 9 14 9 17C9 21 15 21 15 17C15 15 13 14 12 11Z"),
        ),
    },
    {
        "name": "bitcrusher",
        "category": "Audio Effects",
        "aliases": ["SAMPLE_REDUCER"],
        "description": "Bit-depth reduction shown as quantized steps",
        "shape": (
            polyline(
                [
                    (3, 18),
                    (7.5, 18),
                    (7.5, 14),
                    (12, 14),
                    (12, 10),
                    (16.5, 10),
                    (16.5, 6),
                    (21, 6),
                ],
                2,
            )
        ),
    },
    {
        "name": "phase_vocoder",
        "category": "Audio Effects",
        "aliases": ["MICROSCOPE", "SPECTRAL_VOCODER"],
        "description": "Separate phase vocoder analysis and resynthesis spectral banks",
        "shape": union(
            line_h(2, 4, 8),
            line_h(14, 20, 8),
            line_v(3.5, 11, 7),
            line_v(8.5, 7, 11),
            line_v(15.5, 6, 11),
            line_v(20.5, 6, 6),
        ),
    },
    {
        "name": "spectral_blur",
        "category": "Audio Effects",
        "aliases": ["BLUR_OFF", "DIFFUSION"],
        "description": "Spectral diffusion from distinct bins into scattered grains",
        "shape": (
            union(
                *(
                    circle(x, y, r)
                    for x, y, r in [
                        (4, 7, 1.8),
                        (4, 12, 1.8),
                        (4, 17, 1.8),
                        (9, 6, 1.5),
                        (9, 11, 1.5),
                        (9, 16, 1.5),
                        (14, 8, 1.25),
                        (14, 13, 1.25),
                        (14, 18, 1.25),
                        (19, 5, 1.1),
                        (19, 10, 1.1),
                        (19, 15, 1.1),
                        (21, 19, 1.1),
                    ]
                )
            )
        ),
    },
    {
        "name": "pitch_shifter",
        "category": "Audio Effects",
        "aliases": ["TRANSPOSE"],
        "description": "Pitch transposition: musical note beside an upward pitch arrow",
        "shape": (
            union(
                circle(6, 18, 3.5),
                stroke("M8.5 18V5L13 4", 2),
                stroke("M18 19V6M14.5 9.5L18 6L21.5 9.5", 2),
            )
        ),
    },
    {
        "name": "stereo_widener",
        "category": "Audio Effects",
        "aliases": ["STEREO_WIDTH"],
        "description": "Stereo widening with outward arrows from the center",
        "shape": (
            union(
                line_v(12, 6, 12, 2),
                shape("M2 12L7 7V11H9V13H7V17Z"),
                shape("M22 12L17 7V11H15V13H17V17Z"),
            )
        ),
    },
    {
        "name": "effect_chain",
        "category": "Audio Effects",
        "aliases": ["FLASHLIGHT", "FX_CHAIN"],
        "description": "Three serial audio-effect blocks with open processor interiors",
        "shape": union(
            *(stroke_rect(x, 7, 6, 10, 1.7, 1) for x in (1, 9, 17)),
            line_h(7, 12, 2, 1.8),
            line_h(15, 12, 2, 1.8),
        ),
    },
    # --------------------------------------------------------------------------
    # 7. Mixer, Routing & Channel Strip
    # --------------------------------------------------------------------------
    {
        "name": "mixer",
        "category": "Mixer & Routing",
        "aliases": ["EQUALIZER", "CONSOLE"],
        "description": "Three-channel mixer console",
        "shape": (
            union(
                line_v(6, 2, 4, 2.0),
                rect(3, 6, 6, 4, 1.0),
                line_v(6, 10, 12, 2.0),
                line_v(12, 2, 12, 2.0),
                rect(9, 14, 6, 4, 1.0),
                line_v(12, 18, 4, 2.0),
                line_v(18, 2, 8, 2.0),
                rect(15, 10, 6, 4, 1.0),
                line_v(18, 14, 8, 2.0),
            )
        ),
    },
    {
        "name": "fader",
        "category": "Mixer & Routing",
        "aliases": ["CHANNEL_FADER"],
        "description": "Channel fader with a vertical track, broad cap and one-sided level scale",
        "shape": (
            union(
                stroke("M10 3V8.5M10 15.5V21", 2),
                stroke_rect(4, 8.5, 12, 7, 2, 1.5),
                line_h(19, 5, 3, 2),
                line_h(19, 12, 3, 2),
                line_h(19, 19, 3, 2),
            )
        ),
    },
    {
        "name": "pan",
        "category": "Mixer & Routing",
        "aliases": ["BALANCE"],
        "description": "Rotary pan knob with a centered hub and twelve-o-clock pointer",
        "shape": union(
            stroke("M5.5 20A9.2 9.2 0 1 1 18.5 20", 2),
            stroke("M12 13.5V8", 2),
            circle(12, 13.5, 2.2),
        ),
    },
    {
        "name": "solo",
        "category": "Mixer & Routing",
        "aliases": ["SOLO_BUTTON"],
        "description": "Channel Solo button with a clear S",
        "shape": (
            union(
                stroke_rect(3, 3, 18, 18, 2, 2),
                stroke(
                    "M15 8H10Q8.5 8 8.5 10Q8.5 12 10 12H14Q15.5 12 15.5 14Q15.5 16 14 16H9",
                    1.8,
                ),
            )
        ),
    },
    {
        "name": "mute",
        "category": "Mixer & Routing",
        "aliases": ["MUTE_BUTTON"],
        "description": "Channel Mute button",
        "shape": (
            union(
                stroke_rect(3, 3, 18, 18, 2.0, 3.0),
                shape("M7 7.5h2l3 4.5 3-4.5h2v9h-2v-5l-2.5 3.8h-1L9 11.5v5H7v-9z"),
            )
        ),
    },
    {
        "name": "send",
        "category": "Mixer & Routing",
        "aliases": ["AUX_SEND"],
        "description": "Aux send from the channel to a bus",
        "shape": (union(line_v(5, 3, 18, 2.0), shape("M6 11h9V8l5 4-5 4v-3H6v-2z"))),
    },
    {
        "name": "return",
        "category": "Mixer & Routing",
        "aliases": ["AUX_RETURN"],
        "description": "Aux return arrow entering the receiving channel",
        "shape": (union(line_v(19, 3, 18), shape("M3 11H12V8L17 12L12 16V13H3Z"))),
    },
    {
        "name": "bus_track",
        "category": "Mixer & Routing",
        "aliases": ["GROUP_BUS"],
        "description": "Three channels summed into a group bus output",
        "shape": (union(stroke("M3 6H9V18H3M3 12H15", 2), shape("M14 8L20 12L14 16Z"))),
    },
    {
        "name": "master_track",
        "category": "Mixer & Routing",
        "aliases": ["MASTER_BUS"],
        "description": "Master mix bus crown badge",
        "shape": (
            shape(
                "M3 18h18v2H3v-2zm2-11l4 3.5 3-5.5 3 5.5 4-3.5v9H5V7zm2 7h10v-3.5l-2.5 2L12 8.5 9.5 12.5 7 10.5V14z"
            )
        ),
    },
    {
        "name": "routing",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Modular signal routing connection between two nodes",
        "shape": (
            union(
                circle(5, 5, 2.5),
                circle(19, 19, 2.5),
                sample_curve_ribbon(
                    lambda x: 5 + 14 * (1.0 - math.cos((x - 5) / 14 * math.pi)) / 2.0,
                    5,
                    19,
                    28,
                    2.0,
                ),
            )
        ),
    },
    {
        "name": "sidechain",
        "category": "Mixer & Routing",
        "aliases": ["SIDECHAIN_INPUT"],
        "description": "External sidechain arrow entering the processor",
        "shape": (
            union(
                stroke_rect(10, 4, 11, 16, 2, 1.5),
                shape("M2 11H12V8L17 12L12 16V13H2Z"),
            )
        ),
    },
    {
        "name": "invert_phase",
        "category": "Mixer & Routing",
        "aliases": ["PHASE_FLIP"],
        "description": "Phase inversion 180 deg symbol (Ø)",
        "shape": (union(ring(12, 12, 8.5, 2.0), line_segment(5, 19, 19, 5, 2.0))),
    },
    {
        "name": "stereo_output",
        "category": "Mixer & Routing",
        "aliases": ["SPEAKER"],
        "description": "Studio monitor with tweeter and woofer",
        "shape": (
            union(
                stroke_rect(4, 2, 16, 20, 1.8, 2),
                circle(12, 7, 1.8),
                ring(12, 15, 3.5, 1.8),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 8. Audio & MIDI I/O Hardware
    # --------------------------------------------------------------------------
    {
        "name": "jack_quarter_inch",
        "category": "I/O & Hardware",
        "aliases": ["PHONE_JACK", "AUDIO_PLUG"],
        "description": "Quarter-inch audio plug with a separate tip and wide barrel",
        "shape": rotate(
            union(
                stroke_rect(8, 12, 8, 9.5, 2, 1.3),
                rect(7.5, 11, 9, 2, 0.5),
                rect(10.3, 6.6, 3.4, 5.4),
                shape("M10.3 5.2V3L12 1.6L13.7 3V5.2Z"),
            ),
            45,
        ),
    },
    {
        "name": "xlr",
        "category": "I/O & Hardware",
        "aliases": ["XLR_CONNECTOR"],
        "description": "3-pin balanced microphone XLR connector with 3 distinct pins",
        "shape": (
            union(
                ring(12, 12, 9.0, 2.0),
                circle(12, 7.5, 1.8),
                circle(8.5, 14.5, 1.8),
                circle(15.5, 14.5, 1.8),
                rect(10.5, 3, 3, 2),
            )
        ),
    },
    {
        "name": "midi_din",
        "category": "I/O & Hardware",
        "aliases": ["DIN_5"],
        "description": "5-pin DIN MIDI connector with classic 180 deg pin layout",
        "shape": (
            union(
                ring(12, 12, 9.5, 2.0),
                circle(6.5, 12, 1.5),
                circle(8.2, 8, 1.5),
                circle(12, 6.5, 1.5),
                circle(15.8, 8, 1.5),
                circle(17.5, 12, 1.5),
                rect(10.5, 18, 3, 2),
            )
        ),
    },
    {
        "name": "usb_midi",
        "category": "I/O & Hardware",
        "aliases": ["USB_DEVICE"],
        "description": "Outlined USB-MIDI hardware connector plug with contact slots and strain relief",
        "shape": union(
            stroke_rect(6, 2, 12, 9, 1.8, 1),
            rect(9, 5, 1.9, 2.5),
            rect(13.1, 5, 1.9, 2.5),
            stroke_rect(4, 9, 16, 10, 2, 1.5),
            line_h(9, 14, 6, 1.8),
            line_v(12, 19, 3, 3),
        ),
    },
    {
        "name": "headphones",
        "category": "I/O & Hardware",
        "aliases": ["CANS"],
        "description": "Studio monitoring headphones",
        "shape": (
            union(
                stroke("M4 14V12A8 8 0 0 1 20 12V14", 2),
                rect(3, 12, 4, 9, 1.5),
                rect(17, 12, 4, 9, 1.5),
            )
        ),
    },
    {
        "name": "microphone",
        "category": "I/O & Hardware",
        "aliases": ["CONDENSER_MIC"],
        "description": "Condenser microphone grille, cradle and connected stand",
        "shape": (
            union(
                stroke_rect(8, 2, 8, 12, 2, 4),
                line_h(9, 6, 6, 1.5),
                line_h(9, 9, 6, 1.5),
                stroke("M5 11A7 7 0 0 0 19 11M12 18V21M8 21H16", 2),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 9. DAW Transport & Timing
    # --------------------------------------------------------------------------
    {
        "name": "play",
        "category": "Transport & Sequencer",
        "aliases": ["TRANSPORT_PLAY"],
        "description": "Right-facing play triangle centered by visual weight",
        "shape": shape("M7 3.5L21.5 12L7 20.5Z"),
    },
    {
        "name": "pause",
        "category": "Transport & Sequencer",
        "aliases": ["TRANSPORT_PAUSE"],
        "description": "Dual vertical pause bars",
        "shape": union(rect(6, 5, 4, 14, 1.0), rect(14, 5, 4, 14, 1.0)),
    },
    {
        "name": "stop",
        "category": "Transport & Sequencer",
        "aliases": ["TRANSPORT_STOP"],
        "description": "Solid square stop button",
        "shape": rect(5, 5, 14, 14, 1.5),
    },
    {
        "name": "record",
        "category": "Transport & Sequencer",
        "aliases": ["TRANSPORT_RECORD"],
        "description": "Solid circle record dot",
        "shape": circle(12, 12, 7.5),
    },
    {
        "name": "rewind",
        "category": "Transport & Sequencer",
        "aliases": ["FAST_REWIND"],
        "description": "Fast rewind transport playback",
        "shape": shape("M11 12l8-6v12z M3 12l8-6v12z"),
    },
    {
        "name": "fast_forward",
        "category": "Transport & Sequencer",
        "aliases": ["FFWD"],
        "description": "Fast forward transport playback",
        "shape": shape("M5 6l8 6-8 6z M13 6l8 6-8 6z"),
    },
    {
        "name": "skip_back",
        "category": "Transport & Sequencer",
        "aliases": ["RETURN_TO_ZERO"],
        "description": "Return to bar 1 / previous marker",
        "shape": union(rect(5, 5, 2.5, 14, 0.8), shape("M18 6l-9 6 9 6z")),
    },
    {
        "name": "skip_forward",
        "category": "Transport & Sequencer",
        "aliases": ["JUMP_TO_END"],
        "description": "Jump to next marker / song end",
        "shape": union(shape("M6 6l9 6-9 6z"), rect(16.5, 5, 2.5, 14, 0.8)),
    },
    {
        "name": "repeat",
        "category": "Transport & Sequencer",
        "aliases": ["LOOP"],
        "description": "Cycle playback loop region toggle",
        "shape": (
            shape("M7 7h10v3l4-4-4-4v3H5v6h2V7zm10 10H7v-3l-4 4 4 4v-3h12v-6h-2v4z")
        ),
    },
    {
        "name": "speed",
        "category": "Transport & Sequencer",
        "aliases": ["BPM", "TEMPO"],
        "description": "Tempo clock with two clear hands",
        "shape": (union(ring(12, 12, 9, 2), stroke("M12 6V12L16 15", 2))),
    },
    {
        "name": "metronome",
        "category": "Transport & Sequencer",
        "aliases": ["CLICK"],
        "description": "Pyramid metronome with a clear swinging pendulum and sliding weight",
        "shape": union(
            stroke("M4 21L8.5 3H13L17.5 21Z", 2),
            stroke("M9 17L21 5", 2),
            rotate(rect(15.7, 5.55, 5.6, 3.9, 0.5), 45, 18.5, 7.5),
        ),
    },
    {
        "name": "tap_tempo",
        "category": "Transport & Sequencer",
        "aliases": ["TAP"],
        "description": "Finger tapping a solid tempo pad",
        "shape": union(
            rect(3, 18, 18, 3.5, 1.5),
            stroke("M6 11L10 15H16L18 11L14 9V5A2 2 0 0 0 10 5V12", 1.9),
            stroke("M6 6L4.5 4.5M18 6L19.5 4.5", 1.8),
        ),
    },
    {
        "name": "punch_in",
        "category": "Transport & Sequencer",
        "aliases": ["PUNCH_REC_IN"],
        "description": "Punch-in: record enters the region at its left boundary",
        "shape": (
            union(
                line_v(14, 3, 18),
                shape("M2 11H6V8L11 12L6 16V13H2Z"),
                circle(19, 6, 2.3),
            )
        ),
    },
    {
        "name": "punch_out",
        "category": "Transport & Sequencer",
        "aliases": ["PUNCH_REC_OUT"],
        "description": "Punch-out: record leaves the region at its right boundary",
        "shape": (
            union(
                line_v(10, 3, 18),
                shape("M13 11H17V8L22 12L17 16V13H13Z"),
                circle(5, 6, 2.3),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 10. Arrangement, Piano Roll & Note Editing
    # --------------------------------------------------------------------------
    {
        "name": "piano",
        "category": "Arrangement & Piano Roll",
        "aliases": ["KEYBOARD"],
        "description": "Piano keyboard with aligned black keys and white-key dividers",
        "shape": (
            union(
                stroke_rect(3, 4, 18, 16, 1.8, 1),
                rect(8, 4, 2.5, 9),
                rect(13.5, 4, 2.5, 9),
                line_v(9.25, 13, 6, 1.5),
                line_v(14.75, 13, 6, 1.5),
            )
        ),
    },
    {
        "name": "piano_roll",
        "category": "Arrangement & Piano Roll",
        "aliases": ["MIDI_EDITOR"],
        "description": "Piano roll with keyboard strip and three spaced MIDI notes",
        "shape": (
            union(
                stroke_rect(2, 2, 20, 20, 1.8, 1.5),
                line_v(7, 3, 18, 1.8),
                rect(3, 6.5, 3, 2),
                rect(3, 13.5, 3, 2),
                rect(10, 6.0, 7, 2.2, 0.5),
                rect(13.5, 10.9, 5, 2.2, 0.5),
                rect(10, 15.8, 6, 2.2, 0.5),
            )
        ),
    },
    {
        "name": "step_sequencer",
        "category": "Arrangement & Piano Roll",
        "aliases": ["PAD_GRID"],
        "description": "Three-by-three step grid with distinct filled and empty steps",
        "shape": (
            union(
                *(
                    rect(x, y, 5, 5, 0.8)
                    if (row, col) not in ((1, 1), (2, 0), (2, 2))
                    else stroke_rect(x, y, 5, 5, 1.3, 0.8)
                    for row, y in enumerate((2.5, 9.5, 16.5))
                    for col, x in enumerate((2.5, 9.5, 16.5))
                )
            )
        ),
    },
    {
        "name": "note",
        "category": "Arrangement & Piano Roll",
        "aliases": ["MUSIC_NOTE"],
        "description": "Eighth note",
        "shape": union(
            circle(8.5, 17, 3.5),
            line_v(11, 4, 13, 2.0),
            shape("M11 4c3.5 0 6 1.8 6 5v1c-2-.6-3.8-.8-6-1.2V4z"),
        ),
    },
    {
        "name": "note_double",
        "category": "Arrangement & Piano Roll",
        "aliases": ["BEAMED_NOTES"],
        "description": "Two beamed eighth notes",
        "shape": union(
            circle(6.5, 18, 3),
            circle(17.5, 16, 3),
            line_v(8.5, 6, 12),
            line_v(19.5, 4, 12),
            shape("M7.5 4.9L20.5 2.6V5.1L7.5 7.4Z"),
        ),
    },
    {
        "name": "chord",
        "category": "Arrangement & Piano Roll",
        "aliases": ["TRIAD"],
        "description": "Three stacked noteheads sharing a single stem",
        "shape": union(
            line_v(15.1, 2, 16.9, 1.9),
            *(rotate(ellipse(12, y, 4.2, 1.9), -14, 12, y) for y in (9, 14.4, 19.8)),
        ),
    },
    {
        "name": "velocity",
        "category": "Arrangement & Piano Roll",
        "aliases": ["NOTE_VELOCITY"],
        "description": "MIDI note velocity stalks with velocity caps",
        "shape": (
            union(
                line_v(5, 9, 11, 2.0),
                circle(5, 7.5, 2.2),
                line_v(10, 5, 15, 2.0),
                circle(10, 4, 2.2),
                line_v(15, 13, 7, 2.0),
                circle(15, 11.5, 2.2),
                line_v(20, 7, 13, 2.0),
                circle(20, 6, 2.2),
                rect(2, 20, 20, 2),
            )
        ),
    },
    {
        "name": "quantize",
        "category": "Arrangement & Piano Roll",
        "aliases": ["GRID_ALIGN"],
        "description": "Two off-grid note blocks pulled by arrows to the nearest grid lines",
        "shape": union(
            line_v(3, 3, 18, 1.8),
            line_v(21, 3, 18, 1.8),
            stroke(
                "M5.9 7.5H10M8.4 5L5.9 7.5L8.4 10M14 16.5H18.1M15.6 14L18.1 16.5L15.6 19"
            ),
            rect(9.6, 5.25, 3.5, 4.5, 0.6),
            rect(10.9, 14.25, 3.5, 4.5, 0.6),
        ),
    },
    {
        "name": "humanize",
        "category": "Arrangement & Piano Roll",
        "aliases": ["GROOVE"],
        "description": "Groove humanize loose timing micro-variations",
        "shape": union(
            circle(6, 8.5, 2.2),
            circle(13, 6.5, 2.2),
            circle(19, 9.5, 2.2),
            circle(8, 17.5, 2.2),
            circle(16, 16.5, 2.2),
            sample_curve_ribbon(
                lambda x: 12.5 - 1.5 * math.sin((x - 4) / 16 * 2 * math.pi),
                4,
                20,
                24,
                1.8,
            ),
        ),
    },
    {
        "name": "arpeggiator",
        "category": "Arrangement & Piano Roll",
        "aliases": ["ARP"],
        "description": "Ascending arpeggio notes with an up-pattern corner",
        "shape": (
            union(
                *(
                    circle(x, y, 2.2)
                    for x, y in [(4, 19), (8.5, 15), (13, 11), (17.5, 7)]
                ),
                stroke("M11 3H21V13", 1.8),
            )
        ),
    },
    {
        "name": "automation",
        "category": "Arrangement & Piano Roll",
        "aliases": ["ENVELOPE_LANE"],
        "description": "Automation lane with three connected curve handles",
        "shape": (
            union(
                stroke_rect(2, 4, 20, 16, 1.8, 1.5),
                stroke("M6 15Q10 15 12 12T18 8", 1.8),
                circle(6, 15, 1.9),
                circle(12, 12, 1.9),
                circle(18, 8, 1.9),
            )
        ),
    },
    {
        "name": "timeline_marker",
        "category": "Arrangement & Piano Roll",
        "aliases": ["SECTION_MARKER"],
        "description": "Timeline arrangement song section marker flag",
        "shape": (union(line_v(6, 3, 18, 2.0), shape("M7 4h12l-3 4.5 3 4.5H7V4z"))),
    },
    {
        "name": "arrangement",
        "category": "Arrangement & Piano Roll",
        "aliases": ["TRACKS_VIEW", "MULTITRACK"],
        "description": "Three-track arrangement with spaced audio or MIDI regions",
        "shape": (
            union(
                stroke_rect(2, 2, 20, 20, 1.8, 1.5),
                rect(5.8, 6.0, 5.4, 2.0, 0.5),
                rect(13.8, 6.0, 4.4, 2.0, 0.5),
                rect(8.2, 11.0, 10.0, 2.0, 0.5),
                rect(5.8, 16.0, 4.4, 2.0, 0.5),
                rect(12.8, 16.0, 5.4, 2.0, 0.5),
            )
        ),
    },
    {
        "name": "audio_clip",
        "category": "Arrangement & Piano Roll",
        "aliases": ["AUDIO_REGION"],
        "description": "Audio clip with a waveform",
        "shape": (
            union(
                stroke_rect(2, 4, 20, 16, 1.8, 1.5),
                polyline([(5, 12), (7, 9), (10, 15), (13, 8), (16, 15), (19, 12)], 1.8),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 11. DAW Editing Tools
    # --------------------------------------------------------------------------
    {
        "name": "tool_pointer",
        "category": "DAW Editing Tools",
        "aliases": ["SELECT_TOOL"],
        "description": "Selection cursor with a narrow pointed arrowhead and straight aligned shaft",
        "shape": rotate(shape("M12 2L6.5 13H10.4V21H13.6V13H17.5Z"), -30),
    },
    {
        "name": "tool_pencil",
        "category": "DAW Editing Tools",
        "aliases": ["DRAW_TOOL"],
        "description": "Precision pencil tool for drawing notes and curves",
        "shape": (
            shape(
                "M3 17.2V21h3.8L18 9.8l-3.8-3.8L3 17.2zM20.7 7.1a1 1 0 000-1.4l-2.4-2.4a1 1 0 00-1.4 0l-1.8 1.8 3.8 3.8 1.8-1.8z"
            )
        ),
    },
    {
        "name": "tool_razor",
        "category": "DAW Editing Tools",
        "aliases": ["SPLIT_TOOL", "RAZOR"],
        "description": "Double-edge razor with side notches and an open central mounting slot",
        "shape": (
            subtract(
                rect(2, 6, 20, 12, 1),
                rect(1, 10, 3, 4, 0.5),
                rect(20, 10, 3, 4, 0.5),
                union(
                    rect(6, 11, 12, 2, 0.5),
                    circle(12, 12, 2.5),
                    rect(6, 10, 2, 4, 0.5),
                    rect(16, 10, 2, 4, 0.5),
                ),
            )
        ),
    },
    {
        "name": "tool_eraser",
        "category": "DAW Editing Tools",
        "aliases": ["ERASER"],
        "description": "Eraser tool for deleting notes and automation points",
        "shape": union(
            stroke("M3 14L14.5 2.5L21.5 9.5L11 20H9Z", 2),
            shape("M8 9L14.5 2.5L21.5 9.5L15 16Z"),
            line_h(8.7, 20, 13.3, 2),
        ),
    },
    {
        "name": "tool_slip",
        "category": "DAW Editing Tools",
        "aliases": ["SLIP_TOOL"],
        "description": "Slip edit tool for shifting audio within clip boundaries",
        "shape": (
            union(
                stroke_rect(2, 5, 20, 14, 2.0, 2.0),
                shape("M5 12l3-3v2h8V9l3 3-3 3v-2H8v2L5 12z"),
            )
        ),
    },
    {
        "name": "tool_glue",
        "category": "DAW Editing Tools",
        "aliases": ["GLUE_TOOL"],
        "description": "Glue bottle with tapered nozzle for merging adjacent clips",
        "shape": (
            union(
                stroke_rect(6, 9, 12, 12, 2.0, 2.0),
                shape("M9.2 9L11.2 2.5H12.8L14.8 9Z"),
                rect(9, 14, 6, 2),
            )
        ),
    },
    {
        "name": "tool_mute",
        "category": "DAW Editing Tools",
        "aliases": ["MUTE_TOOL"],
        "description": "Clip mute tool with a diagonal strike through the region",
        "shape": (
            union(stroke_rect(3, 5, 18, 14, 1.8, 1.5), stroke("M5 3L19 21", 2.2))
        ),
    },
    {
        "name": "tool_zoom",
        "category": "DAW Editing Tools",
        "aliases": ["ZOOM_TOOL"],
        "description": "Zoom-region tool with a selection rectangle inside the magnifier",
        "shape": union(magnifier(), stroke_rect(7, 7, 6, 6, 1.5, 0.5)),
    },
    {
        "name": "tool_hand",
        "category": "DAW Editing Tools",
        "aliases": ["PAN_TOOL"],
        "description": "Hand pan/drag tool with evenly sized fingers and a rounded palm",
        "shape": shape(
            "M3 14.5V8A1.15 1.15 0 0 1 5.3 8V12H6.8V5A1.15 1.15 0 0 1 9.1 5V11H10.6V3A1.15 1.15 0 0 1 12.9 3V11H14.4V5A1.15 1.15 0 0 1 16.7 5V14L18.9 10.7C20.3 8.7 22.8 10.1 21.4 12.6L18.3 18C16.7 20.8 14.3 22 10.9 22C6.5 22 3 19.1 3 14.5Z"
        ),
    },
    {
        "name": "magnet",
        "category": "DAW Editing Tools",
        "aliases": ["SNAP"],
        "description": "Centered horseshoe snap magnet with contrasting pole tips",
        "shape": (
            subtract(
                shape("M4 4H9V13A3 3 0 0 0 15 13V4H20V13A8 8 0 0 1 4 13Z"),
                rect(3, 7, 7, 1.8),
                rect(14, 7, 7, 1.8),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 12. Meters & Visualizers
    # --------------------------------------------------------------------------
    {
        "name": "oscilloscope",
        "category": "Meters & Visualizers",
        "aliases": ["PULSE_LINE"],
        "description": "Real-time cathode ray oscilloscope display",
        "shape": (
            union(
                stroke_rect(2, 3, 20, 18, 2.0, 3.0),
                sample_curve_ribbon(
                    lambda x: 12 - 4.5 * math.sin((x - 4) / 16 * 2 * math.pi),
                    4.5,
                    19.5,
                    28,
                    2.0,
                ),
            )
        ),
    },
    {
        "name": "level_meter",
        "category": "Meters & Visualizers",
        "aliases": ["BAR_CHART_2", "PEAK_METER"],
        "description": "Stereo peak meters with separated LED segments and unequal channel levels",
        "shape": (
            union(
                *(rect(4, y, 6, 3, 0.4) for y in (3, 8, 13, 18)),
                *(rect(14, y, 6, 3, 0.4) for y in (8, 13, 18)),
            )
        ),
    },
    {
        "name": "spectrum_analyzer",
        "category": "Meters & Visualizers",
        "aliases": ["SPECTRUM", "FFT"],
        "description": "Real-time FFT frequency spectrum bars",
        "shape": union(
            *(
                line_v(x, top, 19 - top, 1.9)
                for x, top in zip(
                    (3.5, 6.9, 10.3, 13.7, 17.1, 20.5), (10, 7, 3, 6, 12, 9)
                )
            ),
            line_h(2.5, 19, 19, 2),
        ),
    },
    {
        "name": "goniometer",
        "category": "Meters & Visualizers",
        "aliases": ["VECTORSCOPE", "STEREO_FIELD"],
        "description": "Diamond stereo vectorscope with an upright phase cloud",
        "shape": union(
            stroke("M12 2.5L21.5 12L12 21.5L2.5 12Z", 1.9),
            ellipse(12, 12, 2.4, 5.6),
        ),
    },
    {
        "name": "signal_monitor",
        "category": "Meters & Visualizers",
        "aliases": ["SEARCH_PROBE"],
        "description": "Signal monitoring display with a waveform and connected probe cable",
        "shape": union(
            stroke_rect(2, 3, 20, 12, 2, 1),
            stroke("M5 9h2l2-3 3 6 2-3h5", 1.6),
            stroke("M12 15v5h5", 2),
            ring(19, 20, 2.5, 1.5),
        ),
    },
    {
        "name": "tuner",
        "category": "Meters & Visualizers",
        "aliases": ["PITCH_TUNER"],
        "description": "Pitch tuner with centered needle and flat/sharp direction cues",
        "shape": (
            union(
                stroke("M4 12A8 8 0 0 1 20 12", 2),
                stroke("M12 5V12", 2),
                circle(12, 12, 2),
                line_h(4, 18, 5, 1.8),
                line_h(15, 18, 5, 1.8),
                line_v(17.5, 15.5, 5, 1.8),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # 13. Application & GUI Controls
    # --------------------------------------------------------------------------
    {
        "name": "add",
        "category": "Application & GUI",
        "aliases": ["PLUS"],
        "description": "Add new track, module or file",
        "shape": stroke("M5 12H19M12 5V19", 2.0625),
    },
    {
        "name": "close",
        "category": "Application & GUI",
        "aliases": ["CROSS", "CANCEL"],
        "description": "Close window, pane or dialog",
        "shape": stroke("M6 6L18 18M6 18L18 6", 2),
    },
    {
        "name": "delete_bin",
        "category": "Application & GUI",
        "aliases": ["TRASH"],
        "description": "Delete track, event or asset",
        "shape": (
            shape(
                "M17 6h5v2h-2v13a1 1 0 01-1 1H5a1 1 0 01-1-1V8H2V6h5V3a1 1 0 011-1h8a1 1 0 011 1v3zm1 2H6v12h12V8zm-9 3h2v6H9v-6zm4 0h2v6h-2v-6zM9 4v2h6V4H9z"
            )
        ),
    },
    {
        "name": "edit",
        "category": "Application & GUI",
        "aliases": ["PENCIL"],
        "description": "Edit document or properties with a pencil over an open frame",
        "shape": union(
            stroke("M13 5H4v16h16v-9", 2),
            shape(
                "M3 17.2V21h3.8L18 9.8l-3.8-3.8L3 17.2zM20.7 7.1a1 1 0 000-1.4l-2.4-2.4a1 1 0 00-1.4 0l-1.8 1.8 3.8 3.8 1.8-1.8z"
            ).transform(0.7, 0, 0, 0.7, 6, 0),
        ),
    },
    {
        "name": "file_copy",
        "category": "Application & GUI",
        "aliases": ["DUPLICATE"],
        "description": "Duplicate selected clip or track",
        "shape": (
            union(
                stroke_rect(4, 6, 12, 14, 2.0, 1.5),
                shape("M8 3h10a1.5 1.5 0 011.5 1.5V16h-2V5H8V3z"),
            )
        ),
    },
    {
        "name": "scissors_cut",
        "category": "Application & GUI",
        "aliases": ["CUT"],
        "description": "Symmetric scissors with equally weighted blades for cutting a selection",
        "shape": union(
            ring(6, 6, 3.5, 1.8),
            ring(6, 18, 3.5, 1.8),
            stroke("M8.5 8.5L20 20M8.5 15.5L20 4", 2),
            circle(12, 12, 1.4),
        ),
    },
    {
        "name": "clipboard",
        "category": "Application & GUI",
        "aliases": ["PASTE"],
        "description": "Paste from clipboard",
        "shape": (
            union(
                stroke_rect(4, 5, 16, 17, 2.0, 2.0),
                rect(8.5, 2, 7, 4, 1.2),
                line_h(7.5, 11.5, 9, 1.8),
                line_h(7.5, 16.0, 6.5, 1.8),
            )
        ),
    },
    {
        "name": "folder_add",
        "category": "Application & GUI",
        "aliases": ["NEW_FOLDER"],
        "description": "Create new folder directory",
        "shape": (
            union(
                shape(
                    "M12.4 5H4a2 2 0 00-2 2v10a2 2 0 002 2h16a2 2 0 002-2V9a2 2 0 00-2-2h-8l-1.6-2zM4 7h7.6l1.6 2H20v8H4V7z"
                ),
                line_h(9, 13, 6, 2.0),
                line_v(12, 10, 6, 2.0),
            )
        ),
    },
    {
        "name": "folder_open",
        "category": "Application & GUI",
        "aliases": ["DIRECTORY"],
        "description": "Open folder with a tilted front flap for opening a directory or preset bank",
        "shape": (
            union(
                stroke("M3 19V5H9L12 8H20", 2),
                stroke("M3 19L6 11H22L19 19Z", 2),
            )
        ),
    },
    {
        "name": "save",
        "category": "Application & GUI",
        "aliases": ["FLOPPY"],
        "description": "Outlined floppy disk for saving the project or patch",
        "shape": (
            union(
                stroke("M4 3h12l4 4v14H4V3Z", 2.0),
                stroke("M8 3v6h6V3", 1.8),
                stroke("M7.5 21v-7h9v7", 1.8),
            )
        ),
    },
    {
        "name": "project",
        "category": "Application & GUI",
        "aliases": ["DAW_PROJECT"],
        "description": "DAW project document with a waveform and a clear folded corner",
        "shape": union(
            stroke("M4 21V3h10l6 6v12H4ZM14 3v6h6", 2),
            line_v(8.5, 13, 4),
            line_v(12, 11.5, 7),
            line_v(15.5, 12.5, 5),
        ),
    },
    {
        "name": "export",
        "category": "Application & GUI",
        "aliases": ["BOUNCE", "SHARE"],
        "description": "Export audio mixdown or stems from a document with an outgoing arrow",
        "shape": (
            union(
                stroke("M12 3H4v18h8M7 7h3M7 11h3", 2),
                stroke("M10 16h11M17 12l4 4-4 4", 2),
            )
        ),
    },
    {
        "name": "undo",
        "category": "Application & GUI",
        "aliases": ["HISTORY_BACK"],
        "description": "Undo previous action",
        "shape": (
            shape(
                "M12.5 8c-2.65 0-5.05.99-6.9 2.6L2 7v9h9l-3.62-3.62c1.39-1.16 3.16-1.88 5.12-1.88 3.54 0 6.55 2.31 7.6 5.5l2.37-.78C21.08 11.03 17.15 8 12.5 8z"
            )
        ),
    },
    {
        "name": "redo",
        "category": "Application & GUI",
        "aliases": ["HISTORY_FORWARD"],
        "description": "Redo previously undone action",
        "shape": (
            shape(
                "M18.4 10.6C16.55 8.99 14.15 8 11.5 8c-4.65 0-8.58 3.03-9.96 7.22L3.9 16c1.05-3.19 4.05-5.5 7.6-5.5 1.95 0 3.73.72 5.12 1.88L13 16h9V7l-3.6 3.6z"
            )
        ),
    },
    {
        "name": "settings",
        "category": "Application & GUI",
        "aliases": ["PREFERENCES", "CONFIG"],
        "description": "Settings and audio buffer configuration gear",
        "shape": (
            shape(
                "M12 15.5a3.5 3.5 0 100-7 3.5 3.5 0 000 7zm7.43-2.53c.04-.32.07-.64.07-.97 0-.33-.03-.66-.07-1l2.11-1.63c.19-.15.24-.42.12-.64l-2-3.46c-.12-.22-.39-.31-.61-.22l-2.49 1c-.52-.39-1.06-.73-1.69-.98l-.37-2.65A.506.506 0 0014 2h-4c-.25 0-.46.18-.5.42l-.37 2.65c-.63.25-1.17.59-1.69.98l-2.49-1c-.22-.09-.49 0-.61.22l-2 3.46c-.13.22-.07.49.12.64L4.57 11c-.04.34-.07.67-.07 1 0 .33.03.65.07.97l-2.11 1.66c-.19.15-.25.42-.12.64l2 3.46c.12.22.39.3.61.22l2.49-1.01c.52.4 1.06.74 1.69.99l.37 2.65c.04.24.25.42.5.42h4c.25 0 .46-.18.5-.42l.37-2.65c.63-.26 1.17-.59 1.69-.99l2.49 1.01c.22.08.49 0 .61-.22l2-3.46c.12-.22.07-.49-.12-.64l-2.11-1.66z"
            )
        ),
    },
    {
        "name": "cpu",
        "category": "Application & GUI",
        "aliases": ["DSP_LOAD"],
        "description": "DSP processor chip with a separated center core",
        "shape": (
            union(
                stroke_rect(6, 6, 12, 12, 1.8, 1.5),
                rect(10, 10, 4, 4, 0.5),
                *(
                    rect(x, y, w, h)
                    for x, y, w, h in [
                        (8, 2, 2, 4),
                        (14, 2, 2, 4),
                        (8, 18, 2, 4),
                        (14, 18, 2, 4),
                        (2, 8, 4, 2),
                        (2, 14, 4, 2),
                        (18, 8, 4, 2),
                        (18, 14, 4, 2),
                    ]
                ),
            )
        ),
    },
    {
        "name": "error_warning",
        "category": "Application & GUI",
        "aliases": ["WARNING"],
        "description": "Warning triangle indicator (buffer underrun / clipping)",
        "shape": (shape("M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z")),
    },
    {
        "name": "alert",
        "category": "Application & GUI",
        "aliases": ["ALERT_OCTAGON"],
        "description": "Octagon stop alert indicator",
        "shape": (
            shape(
                "M7.86 2h8.28L22 7.86v8.28L16.14 22H7.86L2 16.14V7.86L7.86 2zM12 17a1 1 0 100-2 1 1 0 000 2zm-1-4h2V7h-2v6z"
            )
        ),
    },
    {
        "name": "information",
        "category": "Application & GUI",
        "aliases": ["INFO"],
        "description": "Information 'i' circle badge",
        "shape": (
            union(ring(12, 12, 9.5, 2.0), rect(11, 10, 2, 7), circle(12, 7, 1.3))
        ),
    },
    {
        "name": "question",
        "category": "Application & GUI",
        "aliases": ["HELP"],
        "description": "Help question mark circle badge",
        "shape": (
            union(
                ring(12, 12, 9.5, 2.0),
                shape(
                    "M11 16h2v2h-2v-2zm1-10c1.66 0 3 1.34 3 3 0 1-.5 1.7-1.2 2.2-.6.4-.8.8-.8 1.8h-2c0-1.5.8-2.2 1.5-2.7.5-.4.8-.7.8-1.3 0-.55-.45-1-1-1s-1 .45-1 1H8c0-1.66 1.34-3 3-3z"
                ),
            )
        ),
    },
    {
        "name": "terminal_box",
        "category": "Application & GUI",
        "aliases": ["CONSOLE_BOX"],
        "description": "DSP script engine terminal console box",
        "shape": (
            union(
                stroke_rect(2, 3, 20, 18, 2.0, 2.0),
                shape("M6 8l4 4-4 4-1.4-1.4L7.2 12 4.6 9.4 6 8zm6 7h6v2h-6v-2z"),
            )
        ),
    },
    {
        "name": "code",
        "category": "Application & GUI",
        "aliases": ["SCRIPT"],
        "description": "DSP formula code angle brackets",
        "shape": (
            shape(
                "M9.4 16.6L4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4zm5.2 0l4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4z"
            )
        ),
    },
    {
        "name": "mind_map",
        "category": "Application & GUI",
        "aliases": ["NODE_GRAPH"],
        "description": "Modular patch graph node network (lines connect to node boundaries)",
        "shape": (
            union(
                circle(6, 7, 2.5),
                circle(18, 7, 2.5),
                circle(12, 17, 2.5),
                line_h(8.5, 7, 7, 1.8),
                line_segment(7.5, 8.5, 10.5, 15, 1.8),
                line_segment(16.5, 8.5, 13.5, 15, 1.8),
            )
        ),
    },
    {
        "name": "palette",
        "category": "Application & GUI",
        "aliases": ["COLOR_PICKER"],
        "description": "Track and clip color picker artist palette",
        "shape": (
            shape(
                "M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c1.4 0 2.5-1.1 2.5-2.5 0-.6-.2-1.2-.6-1.7-.1-.1-.1-.2-.1-.3 0-.3.2-.5.5-.5H16c3.3 0 6-2.7 6-6 0-5-4.5-9-10-9zm-5.5 9c-.8 0-1.5-.7-1.5-1.5S5.7 8 6.5 8s1.5.7 1.5 1.5S7.3 11 6.5 11zm3-4c-.8 0-1.5-.7-1.5-1.5S8.7 4 9.5 4s1.5.7 1.5 1.5S10.3 7 9.5 7zm5 0c-.8 0-1.5-.7-1.5-1.5S13.7 4 14.5 4s1.5.7 1.5 1.5S15.3 7 14.5 7zm3 4c-.8 0-1.5-.7-1.5-1.5S16.7 8 17.5 8s1.5.7 1.5 1.5-.7 1.5-1.5 1.5z"
            )
        ),
    },
    {
        "name": "layout_grid",
        "category": "Application & GUI",
        "aliases": ["MODULE_RACK"],
        "description": "Modular device rack 2x2 grid layout",
        "shape": (
            union(
                stroke_rect(3, 3, 7.5, 7.5, 1.8, 1.0),
                stroke_rect(13.5, 3, 7.5, 7.5, 1.8, 1.0),
                stroke_rect(3, 13.5, 7.5, 7.5, 1.8, 1.0),
                stroke_rect(13.5, 13.5, 7.5, 7.5, 1.8, 1.0),
            )
        ),
    },
    {
        "name": "fullscreen",
        "category": "Application & GUI",
        "aliases": ["MAXIMIZE"],
        "description": "Expand window to fullscreen view",
        "shape": (
            shape(
                "M3 9h2V5h4V3H3v6zm0 6H3v6h6v-2H5v-4H3zm16 4h-4v2h6v-6h-2v4zm2-16h-6v2h4v4h2V3z"
            )
        ),
    },
    {
        "name": "lock",
        "category": "Application & GUI",
        "aliases": ["LOCKED"],
        "description": "Lock track or parameter from editing",
        "shape": (
            union(
                stroke_rect(4, 9, 16, 12, 2.0, 2.0),
                shape(
                    "M8 9V6c0-2.2 1.8-4 4-4s4 1.8 4 4v3h-2V6c0-1.1-.9-2-2-2s-2 .9-2 2v3H8z"
                ),
                circle(12, 15, 1.5),
            )
        ),
    },
    {
        "name": "unlock",
        "category": "Application & GUI",
        "aliases": ["UNLOCKED"],
        "description": "Unlocked padlock with a clearly displaced open shackle",
        "shape": union(
            stroke_rect(4, 9, 16, 12, 2, 2),
            stroke("M12 9V6a4 4 0 0 1 8 0", 2),
            circle(12, 15, 1.5),
        ),
    },
    {
        "name": "eye",
        "category": "Application & GUI",
        "aliases": ["VISIBLE"],
        "description": "Track visibility toggle (visible)",
        "shape": (
            shape(
                "M12 4.5C7 4.5 2.7 7.6 1 12c1.7 4.4 6 7.5 11 7.5s9.3-3.1 11-7.5c-1.7-4.4-6-7.5-11-7.5zM12 17c-2.8 0-5-2.2-5-5s2.2-5 5-5 5 2.2 5 5-2.2 5-5 5zm0-8c-1.7 0-3 1.3-3 3s1.3 3 3 3 3-1.3 3-3-1.3-3-3-3z"
            )
        ),
    },
    {
        "name": "eye_off",
        "category": "Application & GUI",
        "aliases": ["HIDDEN"],
        "description": "Track visibility toggle (hidden)",
        "shape": (
            shape(
                "M12 7c2.8 0 5 2.2 5 5 0 .7-.1 1.3-.4 1.8l2.9 2.9c1.5-1.3 2.7-2.9 3.4-4.7C21.2 7.6 17 4.5 12 4.5c-1.4 0-2.7.2-4 .7l2.2 2.2c.6-.3 1.2-.4 1.8-.4zM2 4.3l2.3 2.3.5.5C3.1 8.3 1.8 10 1 12c1.7 4.4 6 7.5 11 7.5 1.6 0 3-.3 4.4-.8l.4.4L19.7 22 21 20.7 3.3 3 2 4.3zM7.5 9.8l1.6 1.6c0 .2-.1.4-.1.6 0 1.7 1.3 3 3 3 .2 0 .4 0 .6-.1l1.6 1.6c-.7.3-1.4.5-2.2.5-2.8 0-5-2.2-5-5 0-.8.2-1.5.5-2.2z"
            )
        ),
    },
    {
        "name": "link",
        "category": "Application & GUI",
        "aliases": ["CHAIN_LINK"],
        "description": "Link stereo channels or parameters",
        "shape": (
            union(
                shape(
                    "M4 12c0-1.7 1.4-3 3-3h4V7H7c-2.8 0-5 2.2-5 5s2.2 5 5 5h4v-2H7c-1.7 0-3-1.3-3-3z M17 7h-4v2h4c1.7 0 3 1.3 3 3s-1.3 3-3 3h-4v2h4c2.8 0 5-2.2 5-5s-2.2-5-5-5z"
                ),
                rect(8, 11, 8, 2),
            )
        ),
    },
    {
        "name": "unlink",
        "category": "Application & GUI",
        "aliases": ["BROKEN_LINK"],
        "description": "Unlink stereo channels or decouple controls",
        "shape": union(
            stroke("M8 8H7A4 4 0 0 0 7 16H8M16 8H17A4 4 0 0 1 17 16H16", 2),
            stroke("M14 5L10 19", 2),
        ),
    },
    {
        "name": "search",
        "category": "Application & GUI",
        "aliases": ["FIND"],
        "description": "Search preset library and plugin catalog",
        "shape": (magnifier()),
    },
    {
        "name": "more",
        "category": "Application & GUI",
        "aliases": ["MORE_VERT"],
        "description": "Context menu options",
        "shape": union(circle(12, 5, 1.8), circle(12, 12, 1.8), circle(12, 19, 1.8)),
    },
    # --------------------------------------------------------------------------
    # 14. Navigation, Arrows & Checkboxes
    # --------------------------------------------------------------------------
    {
        "name": "arrow_up",
        "category": "Navigation & Checkboxes",
        "aliases": ["UP"],
        "description": "Directional arrow up with a centered shaft and rounded line ends",
        "shape": navigation_arrow(0),
    },
    {
        "name": "arrow_down",
        "category": "Navigation & Checkboxes",
        "aliases": ["DOWN"],
        "description": "Directional arrow down with a centered shaft and rounded line ends",
        "shape": navigation_arrow(180),
    },
    {
        "name": "arrow_left",
        "category": "Navigation & Checkboxes",
        "aliases": ["LEFT"],
        "description": "Directional arrow left with a centered shaft and rounded line ends",
        "shape": navigation_arrow(-90),
    },
    {
        "name": "arrow_right",
        "category": "Navigation & Checkboxes",
        "aliases": ["RIGHT"],
        "description": "Directional arrow right with a centered shaft and rounded line ends",
        "shape": navigation_arrow(90),
    },
    {
        "name": "arrow_left_right",
        "category": "Navigation & Checkboxes",
        "aliases": ["HORIZONTAL_ARROWS"],
        "description": "Bidirectional horizontal arrow with open heads and a centered shaft",
        "shape": navigation_arrow(0, double=True),
    },
    {
        "name": "arrow_up_down",
        "category": "Navigation & Checkboxes",
        "aliases": ["VERTICAL_ARROWS"],
        "description": "Bidirectional vertical arrow with open heads and a centered shaft",
        "shape": navigation_arrow(90, double=True),
    },
    {
        "name": "chevron_up",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHEV_UP"],
        "description": "Minimal chevron arrow up",
        "shape": chevron(0),
    },
    {
        "name": "chevron_down",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHEV_DOWN"],
        "description": "Minimal chevron arrow down",
        "shape": chevron(180),
    },
    {
        "name": "chevron_left",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHEV_LEFT"],
        "description": "Minimal chevron arrow left",
        "shape": chevron(-90),
    },
    {
        "name": "chevron_right",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHEV_RIGHT"],
        "description": "Minimal chevron arrow right",
        "shape": chevron(90),
    },
    {
        "name": "checkbox_blank",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHECKBOX_UNCHECKED"],
        "description": "Unchecked square checkbox",
        "shape": stroke_rect(3, 3, 18, 18, 2.0, 2.0),
    },
    {
        "name": "checkbox_checked",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHECKED"],
        "description": "Checked square checkbox",
        "shape": union(
            stroke_rect(3, 3, 18, 18, 2, 2), stroke("M7.5 12L10.5 15L16.5 9", 2.1)
        ),
    },
    {
        "name": "checkbox_blank_circle",
        "category": "Navigation & Checkboxes",
        "aliases": ["RADIO_BLANK"],
        "description": "Unchecked circular radio button",
        "shape": ring(12, 12, 9.0, 2.0),
    },
    {
        "name": "checkbox_checked_circle",
        "category": "Navigation & Checkboxes",
        "aliases": ["RADIO_CHECKED"],
        "description": "Checked circular radio button with center dot",
        "shape": union(ring(12, 12, 9.0, 2.0), circle(12, 12, 4.5)),
    },
    {
        "name": "checkbox_multiple",
        "category": "Navigation & Checkboxes",
        "aliases": ["MULTI_SELECT"],
        "description": "Multi-selection layered checkboxes",
        "shape": (
            union(
                stroke_rect(2, 6, 14, 14, 2.0, 1.5),
                shape(
                    "M8 2h12a1.5 1.5 0 011.5 1.5V16h-2V4H8V2z M7 13.5l-2-2L3.6 13l3.4 3.4 6-6-1.4-1.4L7 13.5z"
                ),
            )
        ),
    },
    {
        "name": "drag_handle",
        "category": "Navigation & Checkboxes",
        "aliases": ["REORDER", "GRIP"],
        "description": "6-dot grip handle for dragging tracks and effects",
        "shape": (
            union(
                circle(9, 6, 1.8),
                circle(15, 6, 1.8),
                circle(9, 12, 1.8),
                circle(15, 12, 1.8),
                circle(9, 18, 1.8),
                circle(15, 18, 1.8),
            )
        ),
    },
    # --------------------------------------------------------------------------
    # Pertylizer: dedicated DAW functions and general interface controls
    # New icons always receive new codepoints; existing aliases remain stable.
    # --------------------------------------------------------------------------
    {
        "name": "panic",
        "category": "Transport & Sequencer",
        "aliases": ["ALL_SOUND_OFF"],
        "description": "Emergency sound-off siren with radiating alarm rays",
        "shape": union(
            stroke("M6 18V12a6 6 0 0 1 12 0v6", 2),
            rect(3, 18, 18, 3, 1),
            line_v(12, 10, 5),
            line_v(12, 2, 1.5),
            line_segment(3, 6, 5, 8),
            line_segment(19, 8, 21, 6),
        ),
    },
    {
        "name": "modulation_source",
        "category": "Modulation & Logic",
        "aliases": [],
        "description": "Modulation source node with an outgoing northeast arrow",
        "shape": union(ring(6, 18, 3.5, 2), stroke("M9 15L20 4M12 4h8v8", 2)),
    },
    {
        "name": "modulation_destination",
        "category": "Modulation & Logic",
        "aliases": [],
        "description": "Modulation destination node reached by an incoming southwest arrow",
        "shape": union(
            ring(6, 18, 3.5, 2),
            stroke("M20 4L9 15M9 9v6h6", 2),
        ),
    },
    {
        "name": "osc_connection",
        "category": "I/O & Hardware",
        "aliases": ["OPEN_SOUND_CONTROL"],
        "description": "Open Sound Control network with two circular endpoints and broadcast waves",
        "shape": union(
            ring(5.2, 12, 3.2, 1.8),
            ring(18.8, 12, 3.2, 1.8),
            line_h(8.2, 12, 7.6, 2.0),
            stroke(
                "M8.2 6.5A5.2 5.2 0 0 1 15.8 6.5M8.2 17.5A5.2 5.2 0 0 0 15.8 17.5", 1.8
            ),
        ),
    },
    {
        "name": "osc_connection_off",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "Disconnected Open Sound Control endpoints with a central offline cross",
        "shape": union(
            ring(4.8, 12, 3.0, 1.8),
            ring(19.2, 12, 3.0, 1.8),
            stroke("M9.8 9.6L14.2 14.4M14.2 9.6L9.8 14.4", 2.0),
        ),
    },
    {
        "name": "close_circle",
        "category": "Navigation & Checkboxes",
        "aliases": [],
        "description": "Cross inside a circle for cancelled or disabled status",
        "shape": union(ring(12, 12, 10, 2), stroke("M8 8l8 8M8 16l8-8", 2)),
    },
    {
        "name": "signal_source",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "Signal generated by a module and flowing outward to the right",
        "shape": union(
            stroke_rect(2, 5, 9, 14, 2, 1),
            line_h(11, 12, 10),
            stroke("M17 8l4 4-4 4", 2),
            line_v(6.5, 9, 6, 1.8),
        ),
    },
    {
        "name": "signal_sink",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "Signal flowing right into a terminal module with no outgoing signal",
        "shape": union(
            stroke_rect(13, 5, 9, 14, 2, 1),
            line_h(2, 12, 11),
            stroke("M8 8l4 4-4 4", 2),
            line_v(17.5, 9, 6, 1.8),
        ),
    },
    {
        "name": "external_link",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Open another view with an arrow leaving a square",
        "shape": stroke("M10 4H4v16h16v-6M12 12L21 3M14 3h7v7", 2),
    },
    {
        "name": "project_new",
        "category": "Application & GUI",
        "aliases": ["NEW_PROJECT"],
        "description": "New project document with waveform bars, a folded corner and plus badge",
        "shape": union(
            stroke("M11 21H4V3h9l6 6v2M13 3v6h6M7.5 13.5V17M11.5 11.5V15", 2),
            status_mark(18, 18, "new"),
        ),
    },
    {
        "name": "patch_new",
        "category": "Application & GUI",
        "aliases": ["NEW_PATCH"],
        "description": "New synth patch with two connected nodes and a plus badge",
        "shape": union(
            patch_node(2, 3, 7, 6),
            patch_node(2, 15, 7, 6),
            stroke("M9 6h3v12H9", 2),
            status_mark(18, 14, "new"),
        ),
    },
    {
        "name": "patch_presets",
        "category": "Application & GUI",
        "aliases": ["PRESET_BROWSER"],
        "description": "Patch preset list with two clearly separated rows of synth controls",
        "shape": union(
            stroke_rect(2, 2, 20, 20, 1.8, 2),
            *(union(socket(7.5, y), line_h(13, y, 5, 1.8)) for y in (7, 17)),
        ),
    },
    {
        "name": "audio_analyze",
        "category": "Meters & Visualizers",
        "aliases": ["ANALYZE_AUDIO"],
        "description": "Audio spectrum bins beside an inspection magnifier",
        "shape": union(
            ring(15, 14, 5.5, 1.8),
            line_segment(19, 18, 22, 21, 2),
            line_v(3, 9, 6, 1.8),
            line_v(6, 4, 13, 1.8),
            line_v(9, 7, 4, 1.8),
        ),
    },
    {
        "name": "history",
        "category": "Application & GUI",
        "aliases": ["RECENT"],
        "description": "Recent items clock with a counterclockwise history arrow",
        "shape": stroke("M3 10a9 9 0 1 1 1 7M3 4v6h6M12 7v6l4 2", 2),
    },
    {
        "name": "home",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Home view with a roof and open doorway",
        "shape": union(stroke("M2 11L12 3l10 8M5 9v12h5v-7h4v7h5V9", 2)),
    },
    {
        "name": "pin",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Outline pushpin for keeping a target fixed",
        "shape": union(stroke("M8 3h8M9 3v7l-3 4v2h12v-2l-3-4V3M12 16v6", 2)),
    },
    {
        "name": "pin_active",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Filled pushpin indicating a fixed target",
        "shape": union(shape("M7 2h10v3h-2v5l4 5v2H5v-2l4-5V5H7Z"), line_v(12, 17, 5)),
    },
    {
        "name": "unpin",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Pushpin crossed by a diagonal release slash",
        "shape": union(
            subtract(
                stroke("M8 3h8M9 3v7l-3 4v2h12v-2l-3-4V3M12 16v6", 2),
                line_segment(3, 3, 21, 21, 5),
            ),
            stroke("M3 3l18 18", 2),
        ),
    },
    {
        "name": "refresh",
        "category": "Application & GUI",
        "aliases": ["RELOAD"],
        "description": "Two circular arrows for refreshing or rerendering",
        "shape": stroke(
            "M3 10a9 9 0 0 1 16-4M19 2v5h-5M21 14a9 9 0 0 1-16 4M5 22v-5h5", 2
        ),
    },
    {
        "name": "mcp_connection",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "MCP agent terminal with a connected status dot",
        "shape": union(agent_terminal(), status_mark(18, 18, "connected")),
    },
    {
        "name": "mcp_connection_off",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "MCP agent terminal with an offline status cross",
        "shape": union(agent_terminal(), status_mark(18, 18, "offline")),
    },
    {
        "name": "power",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Power control with an open circular switch",
        "shape": stroke("M7 5a9 9 0 1 0 10 0M12 2.2V12", 2.2),
    },
    {
        "name": "effect_active",
        "category": "Audio Effects",
        "aliases": [],
        "description": "Active insert effect with the signal passing through its processor",
        "shape": union(
            stroke_rect(6, 4, 12, 16, 2, 1),
            line_h(2, 12, 4),
            line_h(18, 12, 4),
            stroke("M9 12l2 3 4-6", 2),
        ),
    },
    {
        "name": "effect_bypass",
        "category": "Audio Effects",
        "aliases": ["BYPASS"],
        "description": "Bypassed insert effect with the signal routed around its processor",
        "shape": union(stroke_rect(8, 8, 8, 12, 2, 1), stroke("M2 14h3V3h14v11h3", 2)),
    },
    {
        "name": "synth_module",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "Horizontal synthesizer rack module with a rotary knob and two patch sockets",
        "shape": union(
            stroke_rect(2, 3, 20, 18, 2, 1.5),
            ring(8.5, 12, 3.6, 1.7),
            stroke("M8.5 12L10.8 9.7", 1.7),
            circle(16.5, 8.8, 1.6),
            circle(16.5, 15.2, 1.6),
        ),
    },
    {
        "name": "convolver",
        "category": "Audio Effects",
        "aliases": ["CONVOLUTION"],
        "description": "Convolution impulse crossed with a decaying impulse response",
        "shape": union(
            stroke("M2.5 18H5V5M5 18H7", 2),
            stroke("M9 10L12.5 13.5M9 13.5L12.5 10", 1.8),
            stroke("M14.5 17L16 6L18 19L20 12L22 17", 1.8),
        ),
    },
    {
        "name": "modal_resonator",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "Bank of three narrow resonant modes with different peak heights",
        "shape": union(
            line_h(2, 20.5, 20, 1.8),
            stroke(
                "M2.5 17Q4.5 16 5.5 5Q6.5 16 8.5 17Q11 16 12 9Q13 16 15.5 17Q17.5 16 18.5 3Q19.5 16 21.5 17",
                1.9,
            ),
        ),
    },
    {
        "name": "body_resonance",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "Resonating instrument body with waist, sound hole and bridge",
        "shape": union(
            stroke(
                "M9 3H15C19 3 19 7 17 9Q15 11 18 13C23 17 19 21 12 21S1 17 6 13Q9 11 7 9C5 7 5 3 9 3Z",
                2,
            ),
            circle(12, 9, 2.2),
            line_h(9, 16, 6),
        ),
    },
    {
        "name": "subtract",
        "category": "Navigation & Checkboxes",
        "aliases": ["MINUS"],
        "description": "Minus sign for subtraction or collapsing a group",
        # 88 font units keep the edges on the font grid, so rounding does not
        # change a large fraction of this sparse glyph at small display sizes.
        "shape": stroke("M5 12H19", 2.0625),
    },
    {
        "name": "zoom_in",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Magnifying glass with a plus sign",
        "shape": union(
            magnifier(), union(line_h(6, 10, 8, 1.8), line_v(10, 6, 8, 1.8))
        ),
    },
    {
        "name": "zoom_out",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Magnifying glass with a minus sign",
        "shape": union(magnifier(), line_h(6, 10, 8, 1.8)),
    },
    {
        "name": "waveshaper",
        "category": "Dynamics & Level Shaping",
        "aliases": [],
        "description": "Nonlinear S-shaped transfer curve on input and output axes",
        "shape": union(stroke("M3 3v18h18", 1.8), stroke("M5 17C15 17 9 6 21 6", 2.4)),
    },
    {
        "name": "ensemble_chorus",
        "category": "Audio Effects",
        "aliases": [],
        "description": "Three offset voices combining into a wide ensemble chorus",
        "shape": union(
            *(stroke(f"M3 {y}q3-4 6 0t6 0", 1.7) for y in [5, 12, 19]),
            stroke("M18 4h3v16h-3", 2),
        ),
    },
    {
        "name": "control_script",
        "category": "Modulation & Logic",
        "aliases": [],
        "description": "Control-rate script brackets surrounding stepped modulation",
        "shape": stroke("M6 3H3v18h3M18 3h3v18h-3M7 15h3V9h3v6h4", 2),
    },
    {
        "name": "audio_script",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "Audio-rate script brackets surrounding a bipolar audio wave",
        "shape": stroke("M6 3H3v18h3M18 3h3v18h-3M7 12q2.5-8 5 0t5 0", 2),
    },
    {
        "name": "mod_graph",
        "category": "Modulation & Logic",
        "aliases": [],
        "description": "Modulation graph with one source branching into two destinations",
        "shape": union(
            patch_node(2, 9),
            patch_node(16, 2),
            patch_node(16, 16),
            stroke("M8 12h4V5h4M12 12v7h4", 1.8),
        ),
    },
    {
        "name": "effects",
        "category": "Audio Effects",
        "aliases": ["FX"],
        "description": "FX lettermark for the general audio effects category",
        "shape": stroke("M4 20V4h7M4 11h6M14 5l7 14M14 19l7-14", 2.4),
    },
    {
        "name": "utility",
        "category": "Modulation & Logic",
        "aliases": [],
        "description": "Signal utility combining plus, minus and multiplication operators",
        "shape": stroke("M6 3v8M2 7h8M15 7h7M7 15l6 6M7 21l6-6M17 16h4M17 20h4", 2),
    },
    {
        "name": "sequencer",
        "category": "Transport & Sequencer",
        "aliases": [],
        "description": "Sequencer category with a playhead over three ordered note events",
        "shape": union(
            stroke("M3 20h18M6 4v14", 1.8),
            shape("M3 2h6L6 6Z"),
            rect(9, 7, 4, 3),
            rect(14, 11, 4, 3),
            rect(19, 6, 3, 3),
        ),
    },
    {
        "name": "check_circle",
        "category": "Navigation & Checkboxes",
        "aliases": ["SUCCESS"],
        "description": "Success check mark inside a circle, distinct from a radio dot",
        "shape": union(ring(12, 12, 10, 2), stroke("M7 12l3 3 7-7", 2)),
    },
    {
        "name": "download",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Download arrow pointing down into a tray",
        "shape": stroke("M12 2v13M7 10l5 5 5-5M3 15v6h18v-6", 2),
    },
    {
        "name": "upload",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Upload arrow pointing upward from a tray",
        "shape": stroke("M12 15V2M7 7l5-5 5 5M3 15v6h18v-6", 2),
    },
    {
        "name": "caret_down",
        "category": "Navigation & Checkboxes",
        "aliases": [],
        "description": "Filled downward triangle for a compact dropdown",
        "shape": shape("M5 8h14l-7 9Z"),
    },
    {
        "name": "solo_active",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Engaged solo button using the same S and outer frame as the inactive solo icon",
        "shape": subtract(
            rect(3, 3, 18, 18, 2),
            stroke(
                "M15 8H10Q8.5 8 8.5 10Q8.5 12 10 12H14Q15.5 12 15.5 14Q15.5 16 14 16H9",
                1.8,
            ),
        ),
    },
    {
        "name": "audio_audible",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Audible output speaker with two sound wave arcs",
        "shape": union(
            shape("M3 9h4l5-5v16l-5-5H3Z"), stroke("M15 8q4 4 0 8M18 4q4 8 0 16", 1.8)
        ),
    },
    {
        "name": "routing_internal",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Internal signal routing between sockets inside a module boundary",
        "shape": union(
            stroke_rect(2, 2, 20, 20, 1.8, 2),
            socket(8, 8),
            socket(16, 16),
            stroke("M10.5 8H12v8h1.5", 1.8),
        ),
    },
    {
        "name": "sample_import",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Import an audio sample with an inward arrow and waveform",
        "shape": union(
            stroke("M9 3h12v18H9M2 12h10M8 8l4 4-4 4", 2),
            stroke("M15 8v8M18 10v4", 1.8),
        ),
    },
    {
        "name": "input_monitor",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "Live input monitoring with headphones and an incoming signal arrow",
        "shape": union(
            stroke("M4 15V10a8 8 0 0 1 16 0v5", 2),
            rect(2, 13, 5, 8, 1),
            rect(17, 13, 5, 8, 1),
            stroke("M9 12h6M12 9l3 3-3 3", 1.7),
        ),
    },
    {
        "name": "input_monitor_off",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "Input monitoring disabled with empty headphone cups and a central minus",
        "shape": union(
            # Flat ends stop inside the cup walls and leave the openings clear.
            stroke("M4 13.75V10a8 8 0 0 1 16 0v3.75", 2, False),
            stroke_rect(2, 13, 5, 8, 1.5, 1),
            stroke_rect(17, 13, 5, 8, 1.5, 1),
            line_h(9, 12, 6, 1.8),
        ),
    },
    {
        "name": "midi_connection",
        "category": "I/O & Hardware",
        "aliases": [],
        "description": "MIDI connection with a five-pin port above a connected cable",
        "shape": union(
            ring(12, 10, 8, 1.8),
            *(
                circle(x, y, 1)
                for x, y in ((7.5, 10), (8.8, 6.8), (12, 5.5), (15.2, 6.8), (16.5, 10))
            ),
            stroke("M12 18v3h8", 2),
        ),
    },
    {
        "name": "dot",
        "category": "Navigation & Checkboxes",
        "aliases": [],
        "description": "Small filled dot for color-coded list markers and status",
        "shape": circle(12, 12, 4),
    },
    # --------------------------------------------------------------------------
    # DAW, synthesizer and symmetric UI symbols
    # --------------------------------------------------------------------------
    {
        "name": "mute_active",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Engaged mute button using the same M and outer frame as the inactive mute icon",
        "shape": subtract(
            rect(3, 3, 18, 18, 3.0),
            shape("M7 7.5h2l3 4.5 3-4.5h2v9h-2v-5l-2.5 3.8h-1L9 11.5v5H7v-9z"),
        ),
    },
    {
        "name": "audio_muted",
        "category": "Mixer & Routing",
        "aliases": ["VOLUME_MUTE", "SPEAKER_OFF"],
        "description": "Muted audio output speaker paired with an explicit silence cross",
        "shape": union(
            shape("M3 9h4l5-5v16l-5-5H3Z"),
            stroke("M15.5 9.2l5.2 5.6M20.7 9.2l-5.2 5.6", 2.0),
        ),
    },
    {
        "name": "record_arm",
        "category": "Mixer & Routing",
        "aliases": ["ARM_TRACK", "REC_ARM"],
        "description": "Track record-arm button with an armed record dot inside a channel frame",
        "shape": union(
            stroke_rect(3, 3, 18, 18, 2.0, 2.5),
            circle(12, 12, 3.8),
        ),
    },
    {
        "name": "mono",
        "category": "Mixer & Routing",
        "aliases": ["MONO_CHANNEL"],
        "description": "Single audio channel through one ring matching the stereo ring diameter",
        "shape": union(
            ring(12, 12, 6.5, 1.9),
            line_h(2, 12, 4.5),
            line_h(17.5, 12, 4.5),
        ),
    },
    {
        "name": "stereo",
        "category": "Mixer & Routing",
        "aliases": ["STEREO_CHANNEL"],
        "description": "Dual-channel stereo audio format with two interlocking rings",
        "shape": union(
            ring(9.0, 12, 6.5, 1.9),
            ring(15.0, 12, 6.5, 1.9),
        ),
    },
    {
        "name": "fullscreen_exit",
        "category": "Application & GUI",
        "aliases": ["MINIMIZE", "EXIT_FULLSCREEN"],
        "description": "Exit fullscreen view with four inward corner brackets",
        "shape": shape(
            "M9 3v6H3V7h4V3h2zm6 0h2v4h4v2h-6V3zM3 15h6v6H7v-4H3v-2zm12 0h6v2h-4v4h-2v-6z"
        ),
    },
    {
        "name": "caret_up",
        "category": "Navigation & Checkboxes",
        "aliases": [],
        "description": "Filled upward triangle for compact sorting or collapse",
        "shape": rotate(shape("M5 8h14l-7 9Z"), 180),
    },
    {
        "name": "caret_left",
        "category": "Navigation & Checkboxes",
        "aliases": [],
        "description": "Filled leftward triangle for compact collapse or back navigation",
        "shape": rotate(shape("M5 8h14l-7 9Z"), 90),
    },
    {
        "name": "caret_right",
        "category": "Navigation & Checkboxes",
        "aliases": [],
        "description": "Filled rightward triangle for compact tree expansion",
        "shape": rotate(shape("M5 8h14l-7 9Z"), -90),
    },
    {
        "name": "check",
        "category": "Navigation & Checkboxes",
        "aliases": ["CHECKMARK", "OK"],
        "description": "Standalone check mark for confirmation without a surrounding frame",
        "shape": stroke("M4.5 12.5L9.5 17.5L19.5 6.5", 2.2),
    },
    {
        "name": "more_horizontal",
        "category": "Application & GUI",
        "aliases": ["MORE_HORIZ", "ELLIPSIS"],
        "description": "Horizontal three-dot overflow menu options",
        "shape": union(circle(5, 12, 1.8), circle(12, 12, 1.8), circle(19, 12, 1.8)),
    },
    {
        "name": "portamento",
        "category": "Modulation & Logic",
        "aliases": ["GLIDE", "SLEW"],
        "description": "Smooth pitch glide curve connecting two note heads",
        "shape": union(
            circle(5.5, 17.5, 2.5),
            circle(18.5, 6.5, 2.5),
            stroke("M5.5 17.5C11.5 17.5 12.5 6.5 18.5 6.5", 2.0),
        ),
    },
    {
        "name": "unison",
        "category": "Synthesis & Generators",
        "aliases": ["VOICE_STACK", "DETUNE_VOICES"],
        "description": "Five symmetric detuned unison voice bars centered around a root pitch",
        "shape": union(
            line_h(2.5, 20.0, 19.0, 1.8),
            line_v(4.0, 13.0, 7.0, 1.9),
            line_v(8.0, 8.5, 11.5, 1.9),
            line_v(12.0, 4.0, 16.0, 2.2),
            line_v(16.0, 8.5, 11.5, 1.9),
            line_v(20.0, 13.0, 7.0, 1.9),
        ),
    },
    {
        "name": "legato",
        "category": "Arrangement & Piano Roll",
        "aliases": ["SLUR"],
        "description": "Two musical notes joined overhead by a legato slur arc",
        "shape": union(
            circle(6.65, 17.5, 2.5),
            line_v(8.2, 9.5, 8.0, 1.9),
            circle(16.65, 15.5, 2.5),
            line_v(18.2, 7.5, 8.0, 1.9),
            stroke("M6 7Q12 2.2 18.5 5.2", 2.0),
        ),
    },
    {
        "name": "wave_saw_down",
        "category": "Waveforms",
        "aliases": ["RAMP_DOWN", "SAW_DOWN"],
        "description": "Two-cycle falling sawtooth ramp waveform",
        "shape": polyline([(3, 18), (3, 6), (12, 18), (12, 6), (21, 18)], 2.0),
    },
    {
        "name": "wave_supersaw",
        "category": "Waveforms",
        "aliases": ["SUPERSAW"],
        "description": "Layered detuned supersaw oscillator waveforms",
        "shape": union(
            polyline([(2.5, 18.0), (13.0, 5.0), (13.0, 18.0)], 2.0),
            polyline([(9.5, 19.0), (20.0, 6.0), (20.0, 19.0)], 2.0),
        ),
    },
    {
        "name": "wavefolder",
        "category": "Dynamics & Level Shaping",
        "aliases": ["WAVE_FOLD", "FOLD"],
        "description": "Wavefolder inverting waveform peaks back toward zero past a threshold",
        "shape": stroke(
            "M2.5 12L5.0 5.5L7.5 10.5L10.0 5.5L14.0 18.5L16.5 13.5L19.0 18.5L21.5 12",
            2.0,
        ),
    },
    {
        "name": "freeze",
        "category": "Audio Effects",
        "aliases": ["AUDIO_FREEZE", "TRACK_FREEZE"],
        "description": "Six-branch snowflake for freezing granular buffers, reverb tails or tracks",
        "shape": union(
            *(
                rotate(
                    union(
                        line_v(12, 3, 18, 1.9),
                        stroke(
                            "M9.8 5.4L12 7.6L14.2 5.4M9.8 18.6L12 16.4L14.2 18.6", 1.7
                        ),
                    ),
                    angle,
                )
                for angle in (0, 60, 120)
            )
        ),
    },
    {
        "name": "filter_low_shelf",
        "category": "Filters & EQ",
        "aliases": ["LOW_SHELF"],
        "description": "Low-shelf EQ filter curve boosting low frequencies to a flat shelf",
        "shape": union(
            sample_curve_ribbon(
                lambda x: 6.5 + 8.0 / (1.0 + math.exp(-0.75 * (x - 11.5))),
                3,
                21,
                32,
                2.0,
            ),
            circle(11.5, 10.5, 2.3),
            rect(2, 20, 20, 2),
        ),
    },
    {
        "name": "filter_high_shelf",
        "category": "Filters & EQ",
        "aliases": ["HIGH_SHELF"],
        "description": "High-shelf EQ filter curve boosting high frequencies to a flat shelf",
        "shape": union(
            sample_curve_ribbon(
                lambda x: 6.5 + 8.0 / (1.0 + math.exp(0.75 * (x - 12.5))),
                3,
                21,
                32,
                2.0,
            ),
            circle(12.5, 10.5, 2.3),
            rect(2, 20, 20, 2),
        ),
    },
    {
        "name": "tempo_sync",
        "category": "Transport & Sequencer",
        "aliases": ["BPM_SYNC", "NOTE_SYNC"],
        "description": "Tempo clock paired with a musical note for BPM-locked LFO and delay sync",
        "shape": union(
            stroke("M11 19A7.5 7.5 0 1 1 17 8", 2.0),
            stroke("M10 7.5V11.5L12.8 13", 1.8),
            circle(16.2, 18.8, 2.3),
            stroke("M18.2 18.8V11.2L21.5 12.6", 1.9),
        ),
    },
    {
        "name": "retrigger",
        "category": "Modulation & Logic",
        "aliases": ["KEY_SYNC", "PHASE_RESET"],
        "description": "Vertical phase-reset trigger gate launching a restarted modulation wave",
        "shape": union(
            line_v(3.5, 4, 16, 2.0),
            shape("M4.2 9.2L8.2 12L4.2 14.8Z"),
            sample_curve_ribbon(
                lambda x: 12 - 5.8 * math.sin((x - 9.8) / 11.4 * 2 * math.pi),
                9.8,
                21.2,
                28,
                2.0,
            ),
        ),
    },
    {
        "name": "keytrack",
        "category": "Modulation & Logic",
        "aliases": ["KEY_TRACK", "KEYBOARD_TRACK"],
        "description": "Keyboard tracking slope rising across a keyboard strip",
        "shape": union(
            stroke_rect(3, 14, 18, 7, 1.8, 1.0),
            rect(7.5, 15, 2.2, 3.5),
            rect(14.3, 15, 2.2, 3.5),
            stroke("M4 11L19.5 3.5M14.8 3.5H19.5V8.2", 1.9),
        ),
    },
    {
        "name": "macro",
        "category": "Modulation & Logic",
        "aliases": ["MACRO_KNOB"],
        "description": "Central rotary macro knob radiating modulation links to four corner targets",
        "shape": union(
            ring(12, 12, 4.8, 1.9),
            stroke("M12 12L14.2 9.8", 1.8),
            *(
                union(
                    stroke(
                        f"M{12 + dx * 4.2} {12 + dy * 4.2}L{12 + dx * 7.4} {12 + dy * 7.4}",
                        1.7,
                    ),
                    circle(12 + dx * 7.8, 12 + dy * 7.8, 1.8),
                )
                for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1))
            ),
        ),
    },
    {
        "name": "vibrato",
        "category": "Audio Effects",
        "aliases": ["FM_VIBRATO", "PITCH_MOD"],
        "description": "Frequency-modulated vibrato wave transitioning from wide to narrow cycles",
        "shape": sample_curve_ribbon(
            lambda x: (
                12
                - 6.0
                * math.sin(
                    2
                    * math.pi
                    * (0.9 * ((x - 2.5) / 19) + 1.15 * (((x - 2.5) / 19) ** 2))
                )
            ),
            2.5,
            21.5,
            48,
            1.9,
        ),
    },
    {
        "name": "tape",
        "category": "Audio Effects",
        "aliases": ["TAPE_DELAY", "TAPE_SATURATION"],
        "description": "Reel-to-reel tape reels and playback head for tape delay and saturation",
        "shape": union(
            ring(6.8, 10, 4.6, 2.0),
            ring(17.2, 10, 4.6, 2.0),
            line_h(6.8, 14.6, 10.4, 2.0),
            rect(9.0, 17.8, 6.0, 2.4, 0.8),
        ),
    },
    {
        "name": "wet_dry",
        "category": "Audio Effects",
        "aliases": ["MIX_BLEND", "DRY_WET"],
        "description": "Half-filled droplet representing wet/dry effect blend",
        "shape": union(
            stroke(
                "M12 3C12 3 5.2 10.2 5.2 14.8A6.8 6.8 0 0 0 18.8 14.8C18.8 10.2 12 3 12 3Z",
                2.0,
            ),
            shape("M12 3C12 3 5.2 10.2 5.2 14.8A6.8 6.8 0 0 0 12 21.6Z"),
        ),
    },
    {
        "name": "fade_in",
        "category": "DAW Editing Tools",
        "aliases": ["CLIP_FADE_IN"],
        "description": "Audio clip fade-in curve rising from silence to full level",
        "shape": union(
            stroke("M3 19Q8 6 20 5V19H3Z", 2.0),
            circle(20, 5, 2.2),
        ),
    },
    {
        "name": "fade_out",
        "category": "DAW Editing Tools",
        "aliases": ["CLIP_FADE_OUT"],
        "description": "Audio clip fade-out curve tapering from full level to silence",
        "shape": union(
            stroke("M21 19Q16 6 4 5V19H21Z", 2.0),
            circle(4, 5, 2.2),
        ),
    },
    {
        "name": "crossfade",
        "category": "DAW Editing Tools",
        "aliases": ["XFADE"],
        "description": "Equal-power overlapping fade-out and fade-in crossfade curves",
        "shape": union(
            stroke("M3 5Q12 6 21 19", 2.0),
            stroke("M21 5Q12 6 3 19", 2.0),
            line_h(2.5, 19.5, 19.0, 1.8),
        ),
    },
    {
        "name": "reverse_audio",
        "category": "DAW Editing Tools",
        "aliases": ["REVERSE", "REVERSE_CLIP"],
        "description": "Reversed audio playback arrow pointing left beside waveform bars",
        "shape": union(
            shape("M2.5 12L10 6V18Z"),
            line_v(13.2, 7.5, 9.0, 2.0),
            line_v(16.8, 4.5, 15.0, 2.0),
            line_v(20.4, 8.5, 7.0, 2.0),
        ),
    },
    {
        "name": "time_stretch",
        "category": "DAW Editing Tools",
        "aliases": ["WARP", "STRETCH"],
        "description": "Audio waveform between outward stretch arrows for time stretching and warping",
        "shape": union(
            stroke("M5 8L2 12L5 16M19 8L22 12L19 16", 1.9),
            line_v(8.4, 8, 8, 1.8),
            line_v(12, 4, 16, 2),
            line_v(15.6, 8, 8, 1.8),
        ),
    },
    {
        "name": "normalize",
        "category": "DAW Editing Tools",
        "aliases": ["NORMALIZE_AUDIO"],
        "description": "Audio waveform expanded vertically to touch upper and lower ceiling rails",
        "shape": union(
            line_h(2.5, 3.5, 19.0, 2.0),
            line_h(2.5, 20.5, 19.0, 2.0),
            stroke("M3 12L6 8.5L9.2 17.5L12.5 6.5L15.8 17.2L18.8 9L21 12", 1.9),
        ),
    },
    {
        "name": "star",
        "category": "Application & GUI",
        "aliases": ["FAVORITE"],
        "description": "Outlined five-pointed star for marking favorite presets or patches",
        "shape": stroke(
            "M"
            + "L".join(
                f"{12 + (9.2 if i % 2 == 0 else 4.1) * math.sin(i * math.pi / 5):.2f} "
                f"{12.6 - (9.2 if i % 2 == 0 else 4.1) * math.cos(i * math.pi / 5):.2f}"
                for i in range(10)
            )
            + "Z",
            1.9,
        ),
    },
    {
        "name": "star_active",
        "category": "Application & GUI",
        "aliases": ["FAVORITE_ACTIVE"],
        "description": "Filled five-pointed star indicating a favorited preset or patch",
        "shape": shape(
            "M"
            + "L".join(
                f"{12 + (9.6 if i % 2 == 0 else 4.3) * math.sin(i * math.pi / 5):.2f} "
                f"{12.6 - (9.6 if i % 2 == 0 else 4.3) * math.cos(i * math.pi / 5):.2f}"
                for i in range(10)
            )
            + "Z"
        ),
    },
    {
        "name": "ab_compare",
        "category": "Application & GUI",
        "aliases": ["COMPARE"],
        "description": "Split A/B comparison toggle for comparing synth patches or settings",
        "shape": union(
            stroke("M2.8 18L5.8 6L8.8 18M4.0 14.2H7.6", 1.8),
            line_v(12.0, 4.0, 16.0, 1.8),
            stroke(
                "M15.2 6V18M15.2 6H18.6A2.9 2.9 0 0 1 18.6 11.8H15.2M15.2 11.8H19.0A3.1 3.1 0 0 1 19.0 18H15.2",
                1.8,
            ),
        ),
    },
    {
        "name": "sidebar_left",
        "category": "Application & GUI",
        "aliases": ["PANEL_LEFT"],
        "description": "Window layout toggle with a highlighted left browser sidebar",
        "shape": union(
            stroke_rect(2, 3, 20, 18, 2.0, 2.0),
            rect(3, 4, 6, 16),
        ),
    },
    {
        "name": "sidebar_right",
        "category": "Application & GUI",
        "aliases": ["PANEL_RIGHT"],
        "description": "Window layout toggle with a highlighted right inspector sidebar",
        "shape": union(
            stroke_rect(2, 3, 20, 18, 2.0, 2.0),
            rect(15, 4, 6, 16),
        ),
    },
    {
        "name": "panel_bottom",
        "category": "Application & GUI",
        "aliases": ["DOCK_BOTTOM"],
        "description": "Window layout toggle with a highlighted bottom mixer or editor panel",
        "shape": union(
            stroke_rect(2, 3, 20, 18, 2.0, 2.0),
            rect(3, 14.5, 18, 5.5),
        ),
    },
    # --------------------------------------------------------------------------
    # Modules, sequencing and recording
    # --------------------------------------------------------------------------
    {
        "name": "vector_mixer",
        "category": "Mixer & Routing",
        "aliases": ["XY_MIXER"],
        "description": "XY vector mixer square with four corner sources and a blend point",
        "shape": union(
            stroke_rect(4, 4, 16, 16, 1.8, 1.0),
            circle(4, 4, 2.1),
            circle(20, 4, 2.1),
            circle(4, 20, 2.1),
            circle(20, 20, 2.1),
            circle(14.5, 9.5, 2.5),
        ),
    },
    {
        "name": "la_synth",
        "category": "Synthesis & Generators",
        "aliases": ["LINEAR_ARITHMETIC"],
        "description": "Linear arithmetic synth: sharp attack transient followed by a sustained wave",
        "shape": union(
            stroke("M2.5 14L4.5 4.5L6.5 19.5L8.2 12", 2.0),
            sample_curve_ribbon(
                lambda x: 12 - 4.8 * math.sin((x - 10.5) / 11.0 * 2 * math.pi),
                10.5,
                21.5,
                24,
                2.0,
            ),
        ),
    },
    {
        "name": "pitch_tracker",
        "category": "Meters & Visualizers",
        "aliases": ["PITCH_FOLLOWER"],
        "description": "Audio waveform tracked by a stepped pitch contour above it",
        "shape": union(
            stroke("M3 8.5H9L13 4.5H19.5", 2.0),
            circle(19.5, 4.5, 2.0),
            polyline(
                [
                    (2.5, 16.5),
                    (5.0, 12.8),
                    (7.5, 19.8),
                    (10.0, 13.0),
                    (12.5, 19.6),
                    (15.0, 13.2),
                    (17.5, 19.4),
                    (20.5, 15.8),
                ],
                1.7,
            ),
        ),
    },
    {
        "name": "drift_generator",
        "category": "Modulation & Logic",
        "aliases": ["DRIFT"],
        "description": "Slowly wandering analog drift modulation curve above reference ticks",
        "shape": union(
            stroke("M2.5 14.5C6.5 17 8 7.5 12 10.5C15.5 13 17.5 6 21.5 7.5", 2.0),
            line_h(3, 19, 3.5, 1.8),
            line_h(10.2, 19, 3.6, 1.8),
            line_h(17.5, 19, 3.5, 1.8),
        ),
    },
    {
        "name": "chaotic_osc",
        "category": "Synthesis & Generators",
        "aliases": ["ATTRACTOR"],
        "description": "Chaotic double-lobe attractor orbit oscillator",
        "shape": union(
            stroke(
                "M12 12C9.5 4.8 2.5 5.2 3 11.5C3.5 17.5 9.5 17.5 12 12"
                "C14.5 6.5 20.5 6.5 21 12.5C21.5 18.8 14.5 19.2 12 12",
                1.9,
            ),
            circle(7.0, 11.4, 1.5),
            circle(17.0, 12.6, 1.5),
        ),
    },
    {
        "name": "formant_filter",
        "category": "Filters & EQ",
        "aliases": ["VOWEL_FILTER"],
        "description": "Formant filter response with three rounded vocal resonance peaks",
        "shape": union(
            sample_curve_ribbon(
                lambda x: (
                    17.8
                    - 8.8 * math.exp(-(((x - 5.5) / 2.2) ** 2))
                    - 12.2 * math.exp(-(((x - 12.0) / 2.3) ** 2))
                    - 7.2 * math.exp(-(((x - 18.5) / 2.2) ** 2))
                ),
                2.5,
                21.5,
                44,
                2.0,
            ),
            rect(2, 20, 20, 1.8),
        ),
    },
    {
        "name": "fooglers",
        "category": "Audio Effects",
        "aliases": [],
        "description": "Feedback delay loop with two signal taps along the main path",
        "shape": union(
            stroke("M2.5 15H21.5", 2.0),
            circle(9.0, 15, 2.2),
            circle(15.0, 15, 2.2),
            line_v(9.0, 15, 5.5, 1.8),
            line_v(15.0, 15, 5.5, 1.8),
            stroke("M19 15V7.5Q19 4.5 16 4.5H8Q5 4.5 5 7.5V11", 1.9),
            shape("M2.5 9.8L5 13.2L7.5 9.8Z"),
        ),
    },
    {
        "name": "beat_detector",
        "category": "Meters & Visualizers",
        "aliases": ["ONSET_DETECTOR"],
        "description": "Rhythmic pulses with marked transient onset peaks",
        "shape": union(
            line_h(2.5, 19.5, 19.0, 1.8),
            line_v(5.5, 9.5, 10.0, 2.0),
            line_v(12.0, 13.0, 6.5, 2.0),
            line_v(18.5, 9.5, 10.0, 2.0),
            circle(5.5, 5.2, 2.0),
            circle(18.5, 5.2, 2.0),
        ),
    },
    {
        "name": "pad_synth",
        "category": "Synthesis & Generators",
        "aliases": ["PADSYNTH"],
        "description": "Overlapping soft Gaussian spectral peaks for lush pad synthesis",
        "shape": union(
            stroke("M2.5 18.5C5 18.5 6 7.5 9.5 7.5C13 7.5 14 18.5 16.5 18.5", 1.9),
            stroke("M7.5 18.5C10 18.5 11 5.0 14.5 5.0C18 5.0 19 18.5 21.5 18.5", 1.9),
            line_h(2.5, 20.0, 19.0, 1.8),
        ),
    },
    {
        "name": "am_formant",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "Amplitude-modulated formant carrier bars beneath a smooth formant arch",
        "shape": union(
            stroke("M2.5 18.7Q12 -8 21.5 18.7", 2.0),
            line_v(7.5, 9.5, 9.5, 1.9),
            line_v(12.0, 6, 13, 2.0),
            line_v(16.5, 9.5, 9.5, 1.9),
            line_h(1.5, 19.6, 21.0, 1.8),
        ),
    },
    {
        "name": "tilt_eq",
        "category": "Filters & EQ",
        "aliases": ["FILTER_TILT"],
        "description": "Tilt equalizer sloping straight through a central frequency pivot",
        "shape": union(
            stroke("M3 16.8L21 5.2", 2.0),
            circle(12, 11.0, 2.5),
            line_h(3.0, 11.0, 3.0, 1.6),
            line_h(18.0, 11.0, 3.0, 1.6),
            rect(2, 20, 20, 1.8),
        ),
    },
    {
        "name": "univibe",
        "category": "Audio Effects",
        "aliases": ["OPTICAL_VIBE"],
        "description": "Asymmetric rotating optical modulation orbit with off-center lamp node",
        "shape": union(
            rotate(
                stroke("M16.2 16.8A8.2 5.8 0 1 1 18.8 9.2", 2.0),
                -25,
            ),
            shape("M17.5 4.2L20.8 9.8L14.5 9.6Z"),
            circle(13.6, 12.2, 2.5),
        ),
    },
    {
        "name": "crossover_splitter",
        "category": "Filters & EQ",
        "aliases": ["CROSSOVER"],
        "description": "Two crossing low-pass and high-pass filter bands meeting at a crossover node",
        "shape": union(
            stroke("M3 5H6C13 5 14 16 21 16M3 16C10 16 11 5 18 5H21", 1.9),
            circle(12, 10.5, 2.25),
            line_h(2, 20, 20, 1.8),
        ),
    },
    {
        "name": "vocoder",
        "category": "Audio Effects",
        "aliases": ["CHANNEL_VOCODER"],
        "description": "Two input signals processed through a parallel multi-band filter bank",
        "shape": union(
            stroke("M2.5 7.5H6.5M2.5 16.5H6.5", 2.0),
            rect(8.2, 4.5, 6.8, 2.8, 0.7),
            rect(8.2, 10.6, 6.8, 2.8, 0.7),
            rect(8.2, 16.7, 6.8, 2.8, 0.7),
            stroke("M16.5 12H21.2M18.6 9.2L21.4 12L18.6 14.8", 2.0),
        ),
    },
    {
        "name": "voice_synth",
        "category": "Synthesis & Generators",
        "aliases": ["SPEECH_SYNTH"],
        "description": "Stylized open speaking mouth emitting radiating vocal sound waves",
        "shape": union(
            stroke(
                "M2.8 12.0C5.2 6.8 9.2 6.8 11.4 10.0M2.8 12.0C5.2 17.2 9.2 17.2 11.4 14.0",
                2.0,
            ),
            stroke("M14.8 8.8Q17.8 12.0 14.8 15.2M18.4 5.8Q22.2 12.0 18.4 18.2", 1.9),
        ),
    },
    {
        "name": "vocal_tract",
        "category": "Synthesis & Generators",
        "aliases": ["ARTICULATORY"],
        "description": "Simplified acoustic cross-section of a vocal tract tube",
        "shape": union(
            stroke("M5 20.5V11Q5 4 12 4H20.5", 2.0),
            stroke("M11.5 20.5V13.5Q11.5 10.2 14.8 10.2H17.2L20.5 12.2", 2.0),
            line_h(5.8, 19.5, 5.0, 1.8),
        ),
    },
    {
        "name": "fof",
        "category": "Synthesis & Generators",
        "aliases": ["FOF_SYNTH"],
        "description": "Formant-wave-function series of repeating decaying sine bursts",
        "shape": union(
            stroke("M2.2 12L4.0 5.0L6.0 17.5L8.0 8.8L10.0 14.2L11.2 12", 1.8),
            stroke("M12.5 12L14.3 5.0L16.3 17.5L18.3 8.8L20.3 14.2L21.8 12", 1.8),
        ),
    },
    {
        "name": "sid_oscillator",
        "category": "Synthesis & Generators",
        "aliases": ["SID_CHIP", "CHIPTUNE"],
        "description": "DIP sound microchip containing a retro square waveform",
        "shape": union(
            stroke_rect(5, 4, 14, 16, 1.9, 1.2),
            line_h(2.0, 8.0, 3.0, 1.8),
            line_h(2.0, 12.0, 3.0, 1.8),
            line_h(2.0, 16.0, 3.0, 1.8),
            line_h(19.0, 8.0, 3.0, 1.8),
            line_h(19.0, 12.0, 3.0, 1.8),
            line_h(19.0, 16.0, 3.0, 1.8),
            polyline(
                [
                    (8.0, 14.5),
                    (8.0, 9.5),
                    (12.0, 9.5),
                    (12.0, 14.5),
                    (16.0, 14.5),
                    (16.0, 9.5),
                ],
                1.8,
            ),
        ),
    },
    {
        "name": "spatial_panner",
        "category": "Mixer & Routing",
        "aliases": ["BINAURAL_PANNER", "PANNER_3D"],
        "description": "Top-down listener head surrounded by an orbiting spatial sound source",
        "shape": union(
            circle(12, 12.5, 3.3),
            shape("M10.4 9.8L12 7.5L13.6 9.8Z"),
            stroke("M14.8 4.4A8.4 8.4 0 1 0 20.0 10.2", 1.8),
            circle(18.6, 5.8, 2.4),
        ),
    },
    {
        "name": "granular_fx",
        "category": "Audio Effects",
        "aliases": ["GRANULATOR"],
        "description": "Incoming audio wave dispersing into processed granular grains",
        "shape": union(
            stroke("M2.5 12L4.6 7.2L6.8 16.8L8.6 12", 1.9),
            circle(13.0, 7.8, 1.8),
            circle(13.2, 16.2, 1.8),
            circle(17.2, 12.0, 2.1),
            circle(20.4, 7.2, 1.6),
            circle(20.4, 16.8, 1.6),
        ),
    },
    {
        "name": "tracker",
        "category": "Arrangement & Piano Roll",
        "aliases": ["TRACKER_VIEW"],
        "description": "Vertical tracker grid with three note columns and staggered events",
        "shape": union(
            stroke_rect(2, 2, 20, 20, 1.8, 1.5),
            line_v(8.7, 3, 18, 1.6),
            line_v(15.3, 3, 18, 1.6),
            rect(4.2, 6.2, 2.6, 1.8, 0.4),
            rect(4.2, 13.5, 2.6, 1.8, 0.4),
            rect(10.7, 9.8, 2.6, 1.8, 0.4),
            rect(10.7, 16.2, 2.6, 1.8, 0.4),
            rect(17.2, 6.2, 2.6, 1.8, 0.4),
            rect(17.2, 13.5, 2.6, 1.8, 0.4),
        ),
    },
    {
        "name": "pattern",
        "category": "Arrangement & Piano Roll",
        "aliases": ["MUSICAL_PATTERN"],
        "description": "Musical pattern clip containing varied rhythmic step blocks",
        "shape": union(
            stroke_rect(2, 4, 20, 16, 1.8, 2),
            rect(5.5, 8, 3, 8, 0.5),
            rect(10.3, 12, 2, 4, 0.5),
            rect(14, 9, 4.5, 7, 0.5),
        ),
    },
    {
        "name": "pattern_chain",
        "category": "Arrangement & Piano Roll",
        "aliases": ["SONG_CHAIN"],
        "description": "Two linked musical pattern cards joined in sequence",
        "shape": union(
            stroke_rect(1.5, 5, 8, 14, 1.8, 1.5),
            stroke_rect(14.5, 5, 8, 14, 1.8, 1.5),
            line_h(9, 12, 6, 2),
            line_v(5.5, 9, 6, 1.7),
            line_v(18.5, 9, 6, 1.7),
        ),
    },
    {
        "name": "note_fx",
        "category": "Arrangement & Piano Roll",
        "aliases": ["MIDI_FX"],
        "description": "Musical note paired with a four-pointed effect sparkle",
        "shape": union(
            circle(6.2, 17.2, 2.6),
            stroke("M8.4 17.2V6.2L13.2 7.8", 2.0),
            shape(
                "M17.5 4.5L18.8 8.7L22.5 10.0L18.8 11.3L17.5 15.5L16.2 11.3L12.5 10.0L16.2 8.7Z"
            ),
        ),
    },
    {
        "name": "overdub",
        "category": "Transport & Sequencer",
        "aliases": ["RECORD_OVERDUB"],
        "description": "Record circle with a plus cutout for additive overdub recording",
        "shape": subtract(
            circle(12, 12, 8.6),
            union(line_h(7.5, 12, 9.0, 2.2), line_v(12, 7.5, 9.0, 2.2)),
        ),
    },
    {
        "name": "record_replace",
        "category": "Transport & Sequencer",
        "aliases": ["OVERWRITE_RECORD"],
        "description": "Record dot surrounded by a clockwise replace arrow for overwrite recording",
        "shape": union(
            circle(12, 12.5, 3.5),
            stroke("M19 12.5A7.0 7.0 0 1 1 12 5.5", 2.0),
            shape("M11.8 2.4L16.8 5.5L11.8 8.6Z"),
        ),
    },
    {
        "name": "count_in",
        "category": "Transport & Sequencer",
        "aliases": ["PRE_ROLL"],
        "description": "One-two rhythmic count-in numerals before recording",
        "shape": union(
            line_v(6.5, 5.5, 13.0, 2.0),
            stroke("M4.2 7.6L6.5 5.5", 1.9),
            line_h(4.2, 18.5, 4.6, 1.9),
            stroke(
                "M12.8 8.2A2.9 2.9 0 0 1 18.6 8.2C18.6 11.6 12.8 14.4 12.8 18.4H19.2",
                2.0,
            ),
        ),
    },
    {
        "name": "follow_playhead",
        "category": "Transport & Sequencer",
        "aliases": ["AUTO_SCROLL"],
        "description": "Playhead cursor paired with a rightward follow arrow",
        "shape": union(
            shape("M4.5 3H11.5L8 7.8Z"),
            line_v(8.0, 7.2, 13.8, 2.0),
            stroke("M12.5 12H20.5M17.2 8.5L20.8 12L17.2 15.5", 2.0),
        ),
    },
    {
        "name": "previous_phrase",
        "category": "Transport & Sequencer",
        "aliases": ["PREV_PHRASE"],
        "description": "Jump backward to the previous musical phrase bracket",
        "shape": union(
            stroke("M7.5 5H4V19H7.5", 2.0),
            stroke("M20.5 12H9.5M13.5 8L9.5 12L13.5 16", 2.0),
        ),
    },
    {
        "name": "next_phrase",
        "category": "Transport & Sequencer",
        "aliases": [],
        "description": "Jump forward to the next musical phrase bracket",
        "shape": union(
            stroke("M16.5 5H20V19H16.5", 2.0),
            stroke("M3.5 12H14.5M10.5 8L14.5 12L10.5 16", 2.0),
        ),
    },
    {
        "name": "loop_start",
        "category": "Transport & Sequencer",
        "aliases": ["LOOP_IN"],
        "description": "Left loop boundary brace with an inward loop-start flag",
        "shape": union(
            line_v(4.5, 4.0, 16.0, 2.2),
            line_h(4.5, 5.0, 15.5, 2.0),
            shape("M6.0 9.0L13.8 13.5L6.0 18.0Z"),
        ),
    },
    {
        "name": "loop_end",
        "category": "Transport & Sequencer",
        "aliases": ["LOOP_OUT"],
        "description": "Right loop boundary brace with an inward loop-end flag",
        "shape": union(
            line_v(19.5, 4.0, 16.0, 2.2),
            line_h(4.0, 5.0, 15.5, 2.0),
            shape("M18.0 9.0L10.2 13.5L18.0 18.0Z"),
        ),
    },
    {
        "name": "swing",
        "category": "Arrangement & Piano Roll",
        "aliases": ["SHUFFLE_GROOVE"],
        "description": "Beat marker swung off the center timing grid by a rightward arc",
        "shape": union(
            circle(5.0, 17.2, 2.5),
            line_v(11.5, 13.5, 6.5, 1.8),
            circle(18.5, 17.2, 2.5),
            stroke("M10.8 8.5Q15.2 4.2 18.5 9.8", 2.0),
            shape("M15.2 9.6L19.6 11.4L19.4 6.6Z"),
        ),
    },
    {
        "name": "probability",
        "category": "Modulation & Logic",
        "aliases": ["CHANCE", "NOTE_PROBABILITY"],
        "description": "Percentage symbol for probabilistic note and trigger chance",
        "shape": union(
            ring(7.2, 7.2, 3.2, 1.9),
            ring(16.8, 16.8, 3.2, 1.9),
            stroke("M18.2 5.4L5.8 18.6", 2.0),
        ),
    },
    {
        "name": "scale_snap",
        "category": "Arrangement & Piano Roll",
        "aliases": ["SCALE_LOCK", "KEY_SCALE"],
        "description": "Ascending note steps snapped cleanly against a musical scale rail",
        "shape": union(
            line_v(4.0, 4.0, 16.0, 2.0),
            stroke("M4 17H9.5M4 12H14M4 7H18.5", 1.8),
            circle(10.0, 17.0, 2.2),
            circle(14.5, 12.0, 2.2),
            circle(19.0, 7.0, 2.2),
        ),
    },
    {
        "name": "pitch_bend",
        "category": "Modulation & Logic",
        "aliases": ["BEND_WHEEL"],
        "description": "Pitch wheel housing paired with an upward pitch-bend curve",
        "shape": union(
            stroke_rect(3, 5, 7, 14, 1.9, 2.0),
            line_h(4.2, 12.0, 4.6, 2.0),
            stroke("M13.5 16.5Q18.2 12.5 18.2 6.0M15.4 8.6L18.2 5.6L21.0 8.6", 1.9),
        ),
    },
    {
        "name": "mod_wheel",
        "category": "Modulation & Logic",
        "aliases": ["MODULATION_WHEEL"],
        "description": "Knurled modulation wheel paired with a vertical modulation arrow",
        "shape": union(
            stroke_rect(3.5, 3.5, 9.0, 17.0, 2.0, 2.2),
            line_h(5.8, 7.8, 4.4, 1.8),
            line_h(5.8, 12.0, 4.4, 1.8),
            line_h(5.8, 16.2, 4.4, 1.8),
            stroke("M18.2 18.0V6.0M15.6 8.6L18.2 5.8L20.8 8.6", 1.9),
        ),
    },
    {
        "name": "aftertouch",
        "category": "Modulation & Logic",
        "aliases": ["CHANNEL_PRESSURE", "KEY_PRESSURE"],
        "description": "Piano key pressed downward by a continuous pressure arrow",
        "shape": union(
            stroke_rect(3, 14, 18, 6.5, 2.0, 1.2),
            stroke("M12 3.2V11.2M8.5 8.0L12 11.5L15.5 8.0", 2.0),
            line_h(7.5, 17.2, 9.0, 1.6),
        ),
    },
    # --------------------------------------------------------------------------
    # DAW and modular synthesis
    # --------------------------------------------------------------------------
    {
        "name": "patch_cable",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Hanging curved modular patch cable linking two open jack sockets",
        "shape": union(
            socket(5.5, 6.0),
            socket(18.5, 6.0),
            stroke("M5.5 8.5C5.5 21.0 18.5 21.0 18.5 8.5", 2.0),
        ),
    },
    {
        "name": "cable_add",
        "category": "Mixer & Routing",
        "aliases": ["ADD_CABLE"],
        "description": "Curved modular patch cable paired with an add-connection plus badge",
        "shape": union(
            socket(5.0, 5.8),
            socket(16.8, 5.8),
            stroke("M5.0 8.2C5.0 16.5 10.5 17.5 13.0 14.5", 2.0),
            status_mark(18.0, 18.0, "new"),
        ),
    },
    {
        "name": "cable_remove",
        "category": "Mixer & Routing",
        "aliases": ["REMOVE_CABLE"],
        "description": "Curved modular patch cable paired with a remove-connection cross badge",
        "shape": union(
            socket(5.0, 5.8),
            socket(16.8, 5.8),
            stroke("M5.0 8.2C5.0 16.5 10.5 17.5 13.0 14.5", 2.0),
            status_mark(18.0, 18.0, "offline"),
        ),
    },
    {
        "name": "feedback",
        "category": "Modulation & Logic",
        "aliases": ["FEEDBACK_LOOP"],
        "description": "Forward signal path with an overhead return feedback loop",
        "shape": union(
            stroke("M2.5 18H21M18 15L21 18L18 21", 2),
            stroke("M14.8 18V8Q14.8 5 12 5H8Q5 5 5 8V18", 2),
            shape("M12 1.6L6.5 5L12 8.4Z"),
        ),
    },
    {
        "name": "attenuverter",
        "category": "Modulation & Logic",
        "aliases": ["BIPOLAR_GAIN"],
        "description": "Bipolar rotary attenuverter dial above minus and plus polarity signs",
        "shape": union(
            ring(12, 9.2, 5.4, 1.9),
            stroke("M12 9.2L14.8 6.4", 1.9),
            line_h(3.0, 19.0, 5.0, 1.9),
            line_h(16.0, 19.0, 5.0, 1.9),
            line_v(18.5, 16.5, 5.0, 1.9),
        ),
    },
    {
        "name": "cv",
        "category": "I/O & Hardware",
        "aliases": ["CONTROL_VOLTAGE"],
        "description": "CV lettermark for modular control voltage signals",
        "shape": union(
            stroke("M10.8 7.2A5.2 5.4 0 1 0 10.8 16.8", 2.1),
            stroke("M13.8 6.2L17.2 17.8L20.6 6.2", 2.1),
        ),
    },
    {
        "name": "trigger",
        "category": "Modulation & Logic",
        "aliases": ["TRIG_PULSE"],
        "description": "Short trigger pulse rising sharply from a zero baseline",
        "shape": stroke("M2.5 17H9V5H12L14 17H21.5", 2),
    },
    {
        "name": "clock_divider",
        "category": "Modulation & Logic",
        "aliases": ["CLK_DIV"],
        "description": "Four fast clock pulses divided across a bar into two slower pulses",
        "shape": union(
            line_v(4.0, 4.0, 5.0, 2.0),
            line_v(9.3, 4.0, 5.0, 2.0),
            line_v(14.7, 4.0, 5.0, 2.0),
            line_v(20.0, 4.0, 5.0, 2.0),
            line_h(2.5, 12.0, 19.0, 1.9),
            line_v(6.8, 15.0, 5.0, 2.2),
            line_v(17.2, 15.0, 5.0, 2.2),
        ),
    },
    {
        "name": "fm",
        "category": "Synthesis & Generators",
        "aliases": ["FREQ_MOD"],
        "description": "FM lettermark for frequency modulation synthesis",
        "shape": union(
            stroke("M3.0 18V6H9.5M3.0 12H8.2", 2.0),
            stroke("M12.5 18V6L16.5 13L20.5 6V18", 2.0),
        ),
    },
    {
        "name": "am",
        "category": "Synthesis & Generators",
        "aliases": ["AMP_MOD"],
        "description": "AM lettermark for amplitude modulation synthesis",
        "shape": union(
            stroke("M2 18L6 5L10 18M3.3 14H8.7", 1.8),
            stroke("M13 18V6L17 13L21 6V18", 2),
        ),
    },
    {
        "name": "pwm",
        "category": "Waveforms",
        "aliases": ["PULSE_WIDTH_MOD"],
        "description": "Pulse waveform paired with a bidirectional width-modulation arrow",
        "shape": union(
            stroke("M2.5 19H6.5V11H17.5V19H21.5", 2),
            stroke("M6.5 5H17.5M9 2.5L6.5 5L9 7.5M15 2.5L17.5 5L15 7.5", 1.8),
        ),
    },
    {
        "name": "phase_modulation",
        "category": "Synthesis & Generators",
        "aliases": ["PM_SYNTH"],
        "description": "Phi phase symbol paired with a rightward phase-shift chevron",
        "shape": union(
            ring(10.0, 12.0, 5.8, 2.0),
            line_v(10.0, 3.0, 18.0, 2.0),
            stroke("M18.2 8.5L21.5 12.0L18.2 15.5", 2.0),
        ),
    },
    {
        "name": "osc_sync_soft",
        "category": "Waveforms",
        "aliases": ["SOFT_SYNC"],
        "description": "Soft-sync waveform reversing slope direction beneath a rounded sync arc",
        "shape": union(
            polyline(
                [(2.5, 18.5), (9.0, 6.5), (14.2, 15.0), (17.5, 9.5), (21.5, 18.5)],
                2.0,
            ),
            stroke("M11.6 6.2Q14.2 2.8 16.8 6.2", 1.9),
        ),
    },
    {
        "name": "wave_morph",
        "category": "Waveforms",
        "aliases": ["MORPH_WAVE"],
        "description": "Upper sine wave morphing downward into a lower square wave",
        "shape": union(
            sample_curve_ribbon(
                lambda x: 5.5 - 2.4 * math.sin((x - 3.5) / 17.0 * 2 * math.pi),
                3.5,
                20.5,
                28,
                1.9,
            ),
            stroke("M12 9.2V14.2M9.5 12.0L12 14.5L14.5 12.0", 1.8),
            polyline(
                [
                    (3.5, 20.5),
                    (3.5, 17.0),
                    (12.0, 17.0),
                    (12.0, 20.5),
                    (20.5, 20.5),
                    (20.5, 17.0),
                ],
                1.9,
            ),
        ),
    },
    {
        "name": "polyphony",
        "category": "Synthesis & Generators",
        "aliases": ["POLY_MODE"],
        "description": "Three staggered polyphonic voice notes overlapping in time",
        "shape": union(
            circle(4.2, 6.0, 2.2),
            line_h(8.2, 6.0, 9.5, 2.0),
            circle(7.8, 12.0, 2.2),
            line_h(11.8, 12.0, 9.5, 2.0),
            circle(4.2, 18.0, 2.2),
            line_h(8.2, 18.0, 12.0, 2.0),
        ),
    },
    {
        "name": "monophony",
        "category": "Synthesis & Generators",
        "aliases": ["MONO_MODE"],
        "description": "Single monophonic voice note with a centered sustain bar",
        "shape": union(
            circle(5.2, 12.0, 2.6),
            line_h(9.5, 12.0, 11.5, 2.2),
        ),
    },
    {
        "name": "slice",
        "category": "DAW Editing Tools",
        "aliases": ["SLICE_AUDIO"],
        "description": "Audio waveform split cleanly by a central vertical slice line",
        "shape": union(
            stroke("M2.5 12L4.5 7.5L6.8 16.5L8.4 12", 1.9),
            line_v(12.0, 3.0, 18.0, 2.0),
            stroke("M15.6 12L17.2 7.5L19.5 16.5L21.5 12", 1.9),
        ),
    },
    {
        "name": "slice_marker",
        "category": "DAW Editing Tools",
        "aliases": ["TRANSIENT_MARKER"],
        "description": "Top slice flag pole flanked by sample waveform bars",
        "shape": union(
            shape("M7.5 3.0H16.5L12.0 8.5Z"),
            line_v(12.0, 7.5, 13.5, 2.0),
            line_v(5.2, 11.5, 7.0, 1.9),
            line_v(18.8, 10.0, 10.0, 1.9),
        ),
    },
    {
        "name": "zero_crossing",
        "category": "DAW Editing Tools",
        "aliases": ["ZERO_SNAP"],
        "description": "Rising waveform meets the zero axis at a marked crossing",
        "shape": union(
            line_h(2, 12, 6, 1.8),
            line_h(16, 12, 6, 1.8),
            stroke("M3 20Q6 20 9 15M15 9Q18 4 21 4", 2),
            ring(12, 12, 4.4, 2),
        ),
    },
    {
        "name": "loop_ping_pong",
        "category": "Transport & Sequencer",
        "aliases": ["PING_PONG_LOOP"],
        "description": "Alternating forward and reverse arrows bouncing between two loop walls",
        "shape": union(
            line_v(3.2, 4.5, 15.0, 2.0),
            line_v(20.8, 4.5, 15.0, 2.0),
            stroke("M6.8 8.5H16.8M13.8 5.8L17.0 8.5L13.8 11.2", 1.9),
            stroke("M17.2 15.5H7.2M10.2 12.8L7.0 15.5L10.2 18.2", 1.9),
        ),
    },
    {
        "name": "one_shot",
        "category": "Transport & Sequencer",
        "aliases": ["PLAY_ONCE"],
        "description": "Single playback trigger dot advancing once to a right-hand stop wall",
        "shape": union(
            circle(4.5, 12.0, 2.3),
            stroke("M6.5 12.0H15.8M12.4 8.5L16.0 12.0L12.4 15.5", 2.0),
            line_v(19.8, 5.5, 13.0, 2.2),
        ),
    },
    {
        "name": "sample_trim",
        "category": "DAW Editing Tools",
        "aliases": ["TRIM_CLIP"],
        "description": "Left and right crop brackets trimming a centered audio waveform",
        "shape": union(
            stroke("M6 4H3V20H6M18 4H21V20H18", 2),
            line_v(8.2, 9, 6, 1.8),
            line_v(12, 5.8, 12.4, 2),
            line_v(15.8, 9, 6, 1.8),
        ),
    },
    {
        "name": "root_note",
        "category": "Arrangement & Piano Roll",
        "aliases": ["BASE_KEY"],
        "description": "Keyboard strip with a centered upward triangle marking the root key",
        "shape": union(
            stroke_rect(3, 3.5, 18, 12.5, 1.9, 1.2),
            rect(7.5, 4.5, 2.2, 6.2),
            rect(14.3, 4.5, 2.2, 6.2),
            shape("M9.0 21.2L12.0 16.8L15.0 21.2Z"),
        ),
    },
    {
        "name": "ratchet",
        "category": "Arrangement & Piano Roll",
        "aliases": ["STEP_RATCHET"],
        "description": "Four rapid subdivided step triggers grouped beneath a step bracket",
        "shape": union(
            stroke("M3.0 7.5V4.8H21.0V7.5", 1.9),
            rect(3.8, 10.5, 2.6, 9.5, 0.5),
            rect(8.4, 10.5, 2.6, 9.5, 0.5),
            rect(13.0, 10.5, 2.6, 9.5, 0.5),
            rect(17.6, 10.5, 2.6, 9.5, 0.5),
        ),
    },
    {
        "name": "tie",
        "category": "Arrangement & Piano Roll",
        "aliases": ["NOTE_TIE"],
        "description": "Two equal-pitch notes with downward stems sustained by a tie arc above",
        "shape": union(
            circle(6.5, 11, 2.6),
            line_v(4.85, 11, 10, 1.9),
            circle(17.5, 11, 2.6),
            line_v(15.85, 11, 10, 1.9),
            stroke("M6.5 5.8Q12 1.5 17.5 5.8", 2.0),
        ),
    },
    {
        "name": "rest",
        "category": "Arrangement & Piano Roll",
        "aliases": ["NOTE_REST", "SILENCE_STEP"],
        "description": "Classical quarter-note musical rest symbol",
        "shape": shape(
            "M9 2L16 8.5L12 13L16 18C11 15 9 18 12 22C6 19.8 6.4 14.2 12.5 15L8 10.5L12 6.8L8 2.8Z"
        ),
    },
    {
        "name": "triplet",
        "category": "Arrangement & Piano Roll",
        "aliases": ["TRIPLET_GRID"],
        "description": "Three beamed eighth notes beneath a bold triplet numeral 3",
        "shape": union(
            stroke("M9.8 3H14.5L11.8 5.8C16.2 5.8 14.9 11.6 9.7 9", 1.8),
            line_h(5.5, 13, 14.5, 2),
            *(
                union(line_v(x, 13, 6, 1.8), circle(x - 1.3, 19, 2.2))
                for x in (6.4, 12.8, 19.1)
            ),
        ),
    },
    {
        "name": "dotted_note",
        "category": "Arrangement & Piano Roll",
        "aliases": ["DOTTED_GRID"],
        "description": "Quarter note accompanied by a prominent augmentation dot",
        "shape": union(
            circle(8.5, 16.5, 3.2),
            line_v(10.6, 4.0, 12.5, 2.2),
            circle(17.5, 16.5, 2.4),
        ),
    },
    {
        "name": "ghost_notes",
        "category": "Arrangement & Piano Roll",
        "aliases": ["GHOST_NOTE"],
        "description": "Hollow low-velocity ghost note paired with a solid accented note",
        "shape": union(
            ring(6.45, 16.5, 2.9, 1.6),
            line_v(8.4, 6.0, 10.5, 1.9),
            circle(16.45, 16.5, 2.9),
            line_v(18.4, 6.0, 10.5, 1.9),
            line_h(7.45, 6.2, 11.9, 2.0),
        ),
    },
    {
        "name": "micro_timing",
        "category": "Arrangement & Piano Roll",
        "aliases": ["NUDGE_TIMING"],
        "description": "Note event nudged slightly off a vertical beat grid with a timing arrow",
        "shape": union(
            line_v(11.5, 3.5, 17.0, 1.9),
            rect(15.0, 9.2, 5.5, 5.6, 1.0),
            stroke("M3.5 12.0H8.5M6.2 9.5L8.8 12.0L6.2 14.5", 1.9),
        ),
    },
    {
        "name": "drum_roll",
        "category": "Arrangement & Piano Roll",
        "aliases": ["FLAM", "DRUMSTICKS"],
        "description": "Crossed drumsticks above a drum rim for drum rolls and fills",
        "shape": union(
            stroke("M4.0 5.0L18.5 15.0M20.0 5.0L5.5 15.0", 2.0),
            circle(18.8, 15.2, 1.8),
            circle(5.2, 15.2, 1.8),
            line_h(4.0, 19.8, 16.0, 2.0),
        ),
    },
    {
        "name": "pre_fader",
        "category": "Mixer & Routing",
        "aliases": ["PRE_SEND"],
        "description": "Signal tap branching upward before the channel fader",
        "shape": union(
            line_h(2.5, 16.5, 10.5, 2.0),
            stroke("M7.5 16.5V5.0M4.5 8.0L7.5 4.8L10.5 8.0", 2.0),
            line_v(17.5, 4.0, 16.0, 2.0),
            rect(14.5, 10.5, 6.0, 4.5, 0.9),
        ),
    },
    {
        "name": "post_fader",
        "category": "Mixer & Routing",
        "aliases": ["POST_SEND"],
        "description": "Signal tap branching upward after the channel fader",
        "shape": union(
            line_v(6.5, 4.0, 16.0, 2.0),
            rect(3.5, 10.5, 6.0, 4.5, 0.9),
            line_h(11.0, 16.5, 10.5, 2.0),
            stroke("M16.5 16.5V5.0M13.5 8.0L16.5 4.8L19.5 8.0", 2.0),
        ),
    },
    {
        "name": "gain",
        "category": "Mixer & Routing",
        "aliases": ["PREAMP", "TRIM_GAIN"],
        "description": "Amplifier gain triangle containing a positive gain symbol",
        "shape": union(
            stroke("M4.5 4.5L20.0 12.0L4.5 19.5Z", 2.0),
            line_h(7.4, 12.0, 4.6, 1.7),
            line_v(9.7, 9.7, 4.6, 1.7),
        ),
    },
    {
        "name": "clipping",
        "category": "Meters & Visualizers",
        "aliases": ["OVERLOAD", "PEAK_CLIP"],
        "description": "Meter column hitting an enlarged top overload clipping LED",
        "shape": union(
            rect(4.0, 3.0, 16.0, 4.6, 1.0),
            rect(7.0, 10.0, 10.0, 2.6, 0.6),
            rect(7.0, 14.4, 10.0, 2.6, 0.6),
            rect(7.0, 18.8, 10.0, 2.6, 0.6),
        ),
    },
    {
        "name": "solo_safe",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "Protective shield enclosing an S for solo-safe channel bypass protection",
        "shape": union(
            stroke(
                "M12 2.5L20 5.5V12.0C20 16.8 16.5 19.8 12 21.5C7.5 19.8 4 16.8 4 12.0V5.5Z",
                2.0,
            ),
            stroke(
                "M14.5 8.2H10.5Q9.0 8.2 9.0 10.0Q9.0 11.8 10.5 11.8H13.5Q15.0 11.8 15.0 13.6Q15.0 15.4 13.5 15.4H9.5",
                1.7,
            ),
        ),
    },
    {
        "name": "cue",
        "category": "Mixer & Routing",
        "aliases": ["PFL", "CUE_BUS"],
        "description": "Headphones enclosing a central cue diamond for pre-fader cue listening",
        "shape": union(
            stroke("M4 15V10.2A8 8 0 0 1 20 10.2V15", 2.0),
            rect(2.5, 13.2, 4.4, 7.2, 1.0),
            rect(17.1, 13.2, 4.4, 7.2, 1.0),
            shape("M12 10.0L15.4 13.6L12 17.2L8.6 13.6Z"),
        ),
    },
    {
        "name": "direct_out",
        "category": "Mixer & Routing",
        "aliases": ["CHANNEL_OUT"],
        "description": "Channel fader with a direct outgoing audio arrow",
        "shape": union(
            line_v(6, 3, 18),
            rect(2.5, 14, 7, 4, 0.8),
            stroke("M6 8H21M17.5 4.5L21 8L17.5 11.5", 2),
        ),
    },
    {
        "name": "spectrogram",
        "category": "Meters & Visualizers",
        "aliases": ["WATERFALL"],
        "description": "Time-frequency axes displaying sweeping spectral energy ridges",
        "shape": union(
            stroke("M3 3V21H21", 2),
            stroke("M7 16Q12 16 20 12M7 12Q12 12 20 7M7 8Q12 8 19 2.5", 1.8),
        ),
    },
    {
        "name": "lufs",
        "category": "Meters & Visualizers",
        "aliases": ["LOUDNESS"],
        "description": "Letters LU for loudness units above a scale with a target marker",
        "shape": union(
            stroke("M4 3V13H9.5M13 3V9.5A3.5 3.5 0 0 0 20 9.5V3"),
            line_h(3, 19, 18, 1.8),
            circle(15, 19, 2.6),
        ),
    },
    {
        "name": "true_peak",
        "category": "Meters & Visualizers",
        "aliases": ["INTERSAMPLE_PEAK"],
        "description": "Reconstructed curve peaking through the 0 dBFS ceiling between two lower samples",
        "shape": union(
            line_h(2.5, 8, 4.5, 1.8),
            line_h(17, 8, 4.5, 1.8),
            sample_curve_ribbon(
                lambda x: 19.5 - 15.5 * math.exp(-(((x - 12) / 4) ** 2)), 3, 21, 28, 2.0
            ),
            circle(8, 13.8, 2.2),
            circle(16, 13.8, 2.2),
        ),
    },
    {
        "name": "correlation",
        "category": "Meters & Visualizers",
        "aliases": ["PHASE_CORRELATION"],
        "description": "Horizontal stereo phase-correlation meter with minus and plus polarity cues",
        "shape": union(
            stroke_rect(2.5, 11.5, 19.0, 7.5, 1.9, 1.5),
            line_v(12.0, 11.5, 7.5, 1.8),
            rect(12.0, 12.5, 6.2, 5.5),
            line_h(3.5, 7, 4.5, 1.8),
            line_h(16.0, 7, 4.5, 1.8),
            line_v(18.25, 4.75, 4.5, 1.8),
        ),
    },
    {
        "name": "phase_scope",
        "category": "Meters & Visualizers",
        "aliases": ["LISSAJOUS"],
        "description": "Circular Lissajous phase scope displaying a tilted stereo ellipse",
        "shape": union(
            ring(12, 12, 10, 1.9),
            rotate(
                stroke("M12 6.3A3.1 5.7 0 1 1 12 17.7A3.1 5.7 0 1 1 12 6.3Z", 1.8), 40
            ),
        ),
    },
    {
        "name": "dc_offset",
        "category": "Meters & Visualizers",
        "aliases": ["DC_BIAS"],
        "description": "Waveform shifted above a zero-volt reference axis with an offset arrow",
        "shape": union(
            line_h(2.5, 18.8, 19.0, 1.9),
            sample_curve_ribbon(
                lambda x: 7.0 - 3.2 * math.sin((x - 3.0) / 18.0 * 2 * math.pi),
                3.0,
                21.0,
                28,
                1.9,
            ),
            stroke("M12.0 16.5V11.8M9.8 13.8L12.0 11.4L14.2 13.8", 1.7),
        ),
    },
    {
        "name": "midi_learn",
        "category": "I/O & Hardware",
        "aliases": ["MIDI_MAP"],
        "description": "Target bullseye reticle for MIDI learn and parameter mapping",
        "shape": union(
            ring(12.0, 12.0, 7.0, 2.0),
            circle(12.0, 12.0, 2.5),
            line_v(12.0, 2.0, 3.5, 2.0),
            line_v(12.0, 18.5, 3.5, 2.0),
            line_h(2.0, 12.0, 3.5, 2.0),
            line_h(18.5, 12.0, 3.5, 2.0),
        ),
    },
    {
        "name": "midi_cc",
        "category": "I/O & Hardware",
        "aliases": ["CONTROL_CHANGE"],
        "description": "CC lettermark for MIDI Continuous Controller messages",
        "shape": union(
            stroke("M10.5 7.4A4.8 5.2 0 1 0 10.5 16.6", 2.1),
            stroke("M20.5 7.4A4.8 5.2 0 1 0 20.5 16.6", 2.1),
        ),
    },
    {
        "name": "midi_channel",
        "category": "I/O & Hardware",
        "aliases": ["MIDI_CH"],
        "description": "CH lettermark for selecting a MIDI channel",
        "shape": union(
            stroke("M10.4 7.4A4.8 5.2 0 1 0 10.4 16.6", 2.1),
            stroke("M13.8 6.4V17.6M20.4 6.4V17.6M13.8 12.0H20.4", 2.1),
        ),
    },
    {
        "name": "mpe",
        "category": "I/O & Hardware",
        "aliases": ["POLY_EXPRESSION"],
        "description": "Three separate note touches with independent expression curves",
        "shape": union(
            stroke("M4 6C11 6 13 3 21 3", 1.9),
            stroke("M4 12C8 12 9 9.5 12.5 12S17 14.5 21 12", 1.9),
            stroke("M4 18C11 18 13 21 21 21", 1.9),
            *(circle(4, y, 2) for y in (6, 12, 18)),
        ),
    },
    {
        "name": "midi_clock",
        "category": "I/O & Hardware",
        "aliases": ["CLOCK_SYNC"],
        "description": "Clock dial positioned above a square MIDI timing pulse train",
        "shape": union(
            stroke("M5.8 14.2A7.2 7.2 0 1 1 18.2 14.2", 2.0),
            stroke("M12.0 6.8V10.8L14.8 12.2", 1.8),
            polyline(
                [
                    (2.5, 20.2),
                    (6.5, 20.2),
                    (6.5, 16.6),
                    (10.5, 16.6),
                    (10.5, 20.2),
                    (14.5, 20.2),
                    (14.5, 16.6),
                    (18.5, 16.6),
                    (18.5, 20.2),
                    (21.5, 20.2),
                ],
                1.8,
            ),
        ),
    },
    {
        "name": "sustain_pedal",
        "category": "I/O & Hardware",
        "aliases": ["DAMPER_PEDAL"],
        "description": "Side-profile sustain pedal housing with angled tongue and press arrow",
        "shape": union(
            stroke_rect(2.5, 13.0, 10.5, 7.5, 1.9, 1.2),
            stroke("M13.0 15.2L21.0 10.5", 2.4),
            stroke("M17.5 3.5V8.5M15.0 6.2L17.5 8.8L20.0 6.2", 1.8),
        ),
    },
    {
        "name": "microtuning",
        "category": "Arrangement & Piano Roll",
        "aliases": ["SCALA_TUNING", "TUNING_FORK"],
        "description": "Tuning fork paired with fine pitch-offset ticks for microtuning scales",
        "shape": union(
            stroke("M6.5 3.0V9.8A3.8 3.8 0 0 0 14.1 9.8V3.0M10.3 13.6V21.0", 2.0),
            line_h(17.2, 6.2, 4.2, 1.8),
            line_h(17.2, 10.2, 3.0, 1.8),
            line_h(17.2, 14.2, 4.2, 1.8),
        ),
    },
    {
        "name": "save_as",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Outlined floppy disk with a plus badge for saving under a new name",
        "shape": union(
            stroke("M11.5 21H4V3h12l4 4v4.5", 2.0),
            stroke("M8 3v6h6V3", 1.8),
            status_mark(18.0, 18.0, "new"),
        ),
    },
    {
        "name": "revert",
        "category": "Application & GUI",
        "aliases": ["REVERT_FILE"],
        "description": "Return arrow looping back to a saved vertical baseline",
        "shape": union(
            line_v(3.8, 4.5, 15.0, 2.0),
            stroke("M8.2 9.5H15.2A4.8 4.8 0 0 1 15.2 19.1H9.0", 2.0),
            stroke("M11.6 6.2L8.0 9.5L11.6 12.8", 2.0),
        ),
    },
    {
        "name": "snapshot",
        "category": "Application & GUI",
        "aliases": ["STATE_SNAPSHOT", "CAMERA"],
        "description": "Camera outline for capturing patch or mixer snapshots",
        "shape": union(
            stroke_rect(2.5, 7.0, 19.0, 13.5, 2.0, 2.0),
            stroke("M8.0 7.0L9.5 4.0H14.5L16.0 7.0", 2.0),
            ring(12.0, 13.8, 3.6, 1.9),
        ),
    },
    {
        "name": "preset_previous",
        "category": "Application & GUI",
        "aliases": ["PREV_PRESET"],
        "description": "Preset card paired with a leftward chevron to load the previous preset",
        "shape": union(
            stroke("M7.5 7.8L3.2 12.0L7.5 16.2", 2.0),
            stroke_rect(10.5, 4.0, 11.0, 16.0, 1.9, 1.5),
            line_h(13.2, 9.5, 5.6, 1.8),
            line_h(13.2, 14.5, 5.6, 1.8),
        ),
    },
    {
        "name": "preset_next",
        "category": "Application & GUI",
        "aliases": ["NEXT_PRESET"],
        "description": "Preset card paired with a rightward chevron to load the next preset",
        "shape": union(
            stroke_rect(2.5, 4.0, 11.0, 16.0, 1.9, 1.5),
            line_h(5.2, 9.5, 5.6, 1.8),
            line_h(5.2, 14.5, 5.6, 1.8),
            stroke("M16.5 7.8L20.8 12.0L16.5 16.2", 2.0),
        ),
    },
    {
        "name": "randomize",
        "category": "Modulation & Logic",
        "aliases": ["RANDOMIZE_PATCH"],
        "description": "Crossing shuffle arrows for randomizing synth parameters or sequences",
        "shape": union(
            stroke("M3.0 7.0H7.5L15.5 17.0H20.5M17.5 14.0L20.8 17.0L17.5 20.0", 1.9),
            stroke("M3.0 17.0H7.5L15.5 7.0H20.5M17.5 4.0L20.8 7.0L17.5 10.0", 1.9),
        ),
    },
    {
        "name": "reset_default",
        "category": "Application & GUI",
        "aliases": ["INIT_PATCH", "DEFAULT_VALUE"],
        "description": "Counterclockwise reset arc surrounding a centered default value dot",
        "shape": union(
            stroke("M4.8 12.0A7.2 7.2 0 1 0 7.5 6.4", 2.0),
            stroke("M4.8 4.2V8.8H9.4", 2.0),
            circle(12.0, 12.0, 2.3),
        ),
    },
    {
        "name": "missing_sample",
        "category": "Application & GUI",
        "aliases": ["OFFLINE_SAMPLE"],
        "description": "Audio clip frame with a central question mark indicating a missing sample",
        "shape": union(
            stroke_rect(1.5, 2.5, 21, 19, 1.9, 2),
            line_v(6, 10, 4, 1.8),
            line_v(18, 10, 4, 1.8),
            stroke("M9.6 9A2.4 2.4 0 1 1 13.2 11L12 12V13", 1.8),
            circle(12, 16.7, 1.25),
        ),
    },
    {
        "name": "latency",
        "category": "Meters & Visualizers",
        "aliases": ["AUDIO_LATENCY"],
        "description": "Input pulse above the same pulse delayed on the output",
        "shape": stroke("M2.5 10H5V4H9.5V10H21.5M2.5 20H13.5V14H18V20H21.5", 2),
    },
    {
        "name": "buffer_size",
        "category": "Application & GUI",
        "aliases": ["AUDIO_BUFFER"],
        "description": "Open buffer tray containing three audio block chunks beneath a size span",
        "shape": union(
            stroke("M3.0 8.5V19.0H21.0V8.5", 2.0),
            rect(6.2, 11.2, 2.8, 5.0, 0.5),
            rect(10.6, 11.2, 2.8, 5.0, 0.5),
            rect(15.0, 11.2, 2.8, 5.0, 0.5),
            stroke(
                "M4.5 4.8H19.5M6.8 3.0L4.5 4.8L6.8 6.6M17.2 3.0L19.5 4.8L17.2 6.6", 1.7
            ),
        ),
    },
    {
        "name": "xrun",
        "category": "Application & GUI",
        "aliases": ["BUFFER_UNDERRUN", "DROPOUT"],
        "description": "Audio waveform interrupted by a central glitch bolt indicating an XRUN dropout",
        "shape": union(
            stroke("M2.2 12.0L4.2 8.0L6.4 16.0L8.0 12.0", 1.9),
            shape("M13.6 3.0L9.2 12.6H12.4L10.4 21.0L15.2 11.0H12.0Z"),
            stroke("M16.2 12.0L17.8 8.0L19.8 16.0L21.8 12.0", 1.9),
        ),
    },
    {
        "name": "oversampling",
        "category": "Application & GUI",
        "aliases": ["UPSAMPLE"],
        "description": "Multiplier cross beside an upward rate arrow for DSP oversampling",
        "shape": union(
            stroke("M3.5 8.8L9.8 15.2M9.8 8.8L3.5 15.2", 2.1),
            stroke("M17.0 19.5V4.5M13.2 8.3L17.0 4.5L20.8 8.3", 2.1),
        ),
    },
    {
        "name": "sample_rate",
        "category": "Meters & Visualizers",
        "aliases": ["SAMPLING_RATE", "KHZ"],
        "description": "Discrete sample impulses above and below the zero axis of a sine wave",
        "shape": union(
            line_h(2, 12, 20, 1.8),
            *(
                union(line_v(x, min(y, 12), abs(y - 12), 1.8), circle(x, y, 2))
                for x, y in ((4.5, 7), (9.5, 4), (14.5, 20), (19.5, 17))
            ),
        ),
    },
    {
        "name": "voice_count",
        "category": "Synthesis & Generators",
        "aliases": ["ACTIVE_VOICES"],
        "description": "Three polyphonic voice slots showing two active voices and one open idle slot",
        "shape": union(
            rect(2.5, 6.0, 5.0, 12.0, 1.1),
            rect(9.5, 6.0, 5.0, 12.0, 1.1),
            stroke_rect(16.5, 6.0, 5.2, 12.0, 1.6, 1.1),
        ),
    },
    {
        "name": "commodore",
        "category": "Brand marks",
        "aliases": ["C64", "CHICKEN_LIPS"],
        "description": "Retro Commodore C= emblem with open ring and two beveled flags",
        "shape": union(
            subtract(
                ring(11.4, 12.0, 10.4, 5.0),
                rect(14.3, 1.0, 10.0, 22.0),
            ),
            shape("M14.3 7.5H23L19 11.4H14.3Z"),
            shape("M14.3 12.6H19L23 16.5H14.3Z"),
        ),
    },
    {
        "name": "amiga",
        "category": "Brand marks",
        "aliases": ["AMIGA_CHECK", "AMIGA_V"],
        "description": "Retro Amiga double-checkmark V emblem with parallel angled strokes",
        "shape": union(
            shape("M1 15.3H3.5L6.25 19.9L17 2H19.5L7.5 22H5Z"),
            shape("M4.5 15.3H7L7.5 16.15L6.25 18.25Z"),
            shape("M8.5 22L20.5 2H23L11 22Z"),
        ),
    },
    {
        "name": "play_pause",
        "category": "Transport & Sequencer",
        "aliases": ["TOGGLE_PLAYBACK"],
        "description": "Combined play and pause transport control",
        "shape": union(
            shape("M2.5 5L12 12L2.5 19Z"),
            rect(14, 5, 2.8, 14, 0.7),
            rect(19, 5, 2.8, 14, 0.7),
        ),
    },
    {
        "name": "clip_launch",
        "category": "Transport & Sequencer",
        "aliases": ["LAUNCH_CLIP"],
        "description": "Launch a clip from its session slot",
        "shape": union(stroke_rect(2, 3, 20, 18, 2, 2), shape("M9 7L17 12L9 17Z")),
    },
    {
        "name": "clip_stop",
        "category": "Transport & Sequencer",
        "aliases": ["STOP_CLIP"],
        "description": "Stop playback in a clip slot",
        "shape": union(stroke_rect(2, 3, 20, 18, 2, 2), rect(8, 8, 8, 8, 0.6)),
    },
    {
        "name": "loop_record",
        "category": "Transport & Sequencer",
        "aliases": ["RECORD_LOOP"],
        "description": "Record successive takes around a loop",
        "shape": union(
            stroke("M3 10V5H20M17 2L20 5L17 8M21 14V19H4M7 16L4 19L7 22", 1.9),
            circle(12, 12, 3.5),
        ),
    },
    {
        "name": "track_add",
        "category": "Arrangement & Piano Roll",
        "aliases": ["ADD_TRACK"],
        "description": "Insert a track in the arrangement",
        "shape": track_action(True),
    },
    {
        "name": "track_remove",
        "category": "Arrangement & Piano Roll",
        "aliases": ["REMOVE_TRACK"],
        "description": "Remove a track from the arrangement",
        "shape": track_action(False),
    },
    {
        "name": "midi_clip",
        "category": "Arrangement & Piano Roll",
        "aliases": ["MIDI_REGION"],
        "description": "MIDI clip with four staggered note events",
        "shape": union(
            stroke_rect(2, 4, 20, 16, 1.8, 1.5),
            line_h(5.5, 15.5, 3),
            line_h(8, 11.8, 4.5),
            line_h(12, 8.5, 6.5),
            line_h(14.5, 15.5, 4),
        ),
    },
    {
        "name": "automation_read",
        "category": "Arrangement & Piano Roll",
        "aliases": ["READ_AUTOMATION"],
        "description": "Read automation from a lane marked R",
        "shape": union(
            stroke("M7 15V3H12C18 3 18 10 12 10H7M12 10L17 15", 2.1),
            stroke("M4 21L20 18", 1.8),
            circle(4, 21, 1.8),
            circle(20, 18, 1.8),
        ),
    },
    {
        "name": "automation_write",
        "category": "Arrangement & Piano Roll",
        "aliases": ["WRITE_AUTOMATION"],
        "description": "Write automation to a lane marked W",
        "shape": union(
            stroke("M4 3L7.5 15L12 6L16.5 15L20 3", 2.1),
            stroke("M4 21L20 18", 1.8),
            circle(4, 21, 1.8),
            circle(20, 18, 1.8),
        ),
    },
    {
        "name": "midi_in",
        "category": "I/O & Hardware",
        "aliases": ["MIDI_INPUT"],
        "description": "Five-pin MIDI port receiving note and controller messages",
        "shape": midi_port(True),
    },
    {
        "name": "midi_out",
        "category": "I/O & Hardware",
        "aliases": ["MIDI_OUTPUT"],
        "description": "Five-pin MIDI port sending note and controller messages",
        "shape": midi_port(False),
    },
    {
        "name": "loop_forward",
        "category": "Synthesis & Generators",
        "aliases": ["FORWARD_LOOP"],
        "description": "Repeat a sample from the start boundary to the end",
        "shape": sample_loop(False),
    },
    {
        "name": "loop_reverse",
        "category": "Synthesis & Generators",
        "aliases": ["REVERSE_LOOP"],
        "description": "Repeat a sample from the end boundary to the start",
        "shape": sample_loop(True),
    },
    {
        "name": "dual_mono",
        "category": "Mixer & Routing",
        "aliases": ["DUAL_MONO_CHANNELS"],
        "description": "Two independent mono channels with separate rings",
        "shape": union(ring(6.5, 12, 4.6, 2), ring(17.5, 12, 4.6, 2)),
    },
    {
        "name": "stereo_swap",
        "category": "Mixer & Routing",
        "aliases": ["SWAP_CHANNELS"],
        "description": "Exchange left and right channels with crossed output arrows",
        "shape": stroke(
            "M3 6H6L17 18H21M18 15L21 18L18 21M3 18H6L9 14.6M14 9L17 6H21M18 3L21 6L18 9",
            2,
        ),
    },
    {
        "name": "stem_export",
        "category": "Mixer & Routing",
        "aliases": ["EXPORT_STEMS"],
        "description": "Export separate mixer stems to parallel outputs",
        "shape": union(
            *(
                stroke(f"M3 {y}H10M14 {y}H21M18 {y - 2.4}L21 {y}L18 {y + 2.4}", 1.8)
                for y in (5, 12, 19)
            )
        ),
    },
    {
        "name": "filter_allpass",
        "category": "Filters & EQ",
        "aliases": ["ALL_PASS", "ALLPASS"],
        "description": "All-pass filter with flat magnitude and a descending phase curve",
        "shape": union(
            line_h(2, 4, 20, 2),
            stroke("M3 9H6C14 9 10 20 18 20H21", 1.9),
            circle(12, 14.5, 2.1),
        ),
    },
    {
        "name": "rectifier",
        "category": "Waveforms",
        "aliases": ["FULL_WAVE_RECTIFIER"],
        "description": "Full-wave rectifier folding negative half cycles above zero",
        "shape": union(
            stroke("M3 16C4 1 11 1 12 16C13 1 20 1 21 16", 2), line_h(2, 20, 20, 1.8)
        ),
    },
    {
        "name": "multiband_compressor",
        "category": "Dynamics & Level Shaping",
        "aliases": ["MULTIBAND_COMPRESSION"],
        "description": "Three frequency bands with independent gain reduction knees",
        "shape": union(
            *(
                stroke(f"M{x} 17L{x + 2} {y}L{x + 5} {y - 1}", 1.9)
                for x, y in [(2.5, 8), (9.5, 12), (16.5, 5)]
            ),
            line_h(2, 21, 20, 1.8),
        ),
    },
    {
        "name": "sharp",
        "category": "Arrangement & Piano Roll",
        "aliases": ["ACCIDENTAL_SHARP"],
        "description": "Sharp accidental raising a note by a semitone",
        "shape": union(
            line_v(8, 4, 18, 1.8),
            line_v(16, 2, 18, 1.8),
            stroke("M4 10L20 6M4 18L20 14", 3, False),
        ),
    },
    {
        "name": "flat",
        "category": "Arrangement & Piano Roll",
        "aliases": ["ACCIDENTAL_FLAT"],
        "description": "Flat accidental lowering a note by a semitone",
        "shape": stroke("M8.5 2.5V21C13 18 19 14 16.3 10.5C14.3 8 10.5 10 8.5 13", 2.3),
    },
    {
        "name": "natural",
        "category": "Arrangement & Piano Roll",
        "aliases": ["ACCIDENTAL_NATURAL"],
        "description": "Natural sign cancelling a sharp or flat accidental",
        "shape": union(
            line_v(8, 2, 15.8, 2),
            line_v(16, 6.2, 15.8, 2),
            # The crossbars end flush with the outer edges of both stems.
            shape("M7 8.6L17 5.6V8.4L7 11.4Z"),
            shape("M7 15.6L17 12.6V15.4L7 18.4Z"),
        ),
    },
    {
        "name": "octave_up",
        "category": "Arrangement & Piano Roll",
        "aliases": ["OCTAVE_HIGHER"],
        "description": "Transpose one octave up with an eight and upward arrow",
        "shape": octave_shift(True),
    },
    {
        "name": "octave_down",
        "category": "Arrangement & Piano Roll",
        "aliases": ["OCTAVE_LOWER"],
        "description": "Transpose one octave down with an eight and downward arrow",
        "shape": octave_shift(False),
    },
    {
        "name": "time_signature",
        "category": "Arrangement & Piano Roll",
        "aliases": ["METER_SIGNATURE"],
        "description": "Four-four time signature with stacked beat count and note value",
        "shape": union(
            *(
                stroke(f"M14 {y}L7 {y + 5.5}H17M14 {y}V{y + 8}", 1.9)
                for y in (2.5, 13.5)
            )
        ),
    },
    {
        "name": "match_case",
        "category": "Application & GUI",
        "aliases": ["FONT_FAMILY"],
        "description": "An uppercase A and lowercase a for case-sensitive search",
        "shape": union(
            stroke("M2.5 18L7.5 5L12.5 18M4.2 14H10.8"),
            ring(18, 14.5, 4, 1.9),
            stroke("M21 11V18"),
        ),
    },
    {
        "name": "whole_word",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A short word between two end stops for whole-word search",
        "shape": union(
            stroke("M3 15V19H21V15"),
            ring(8, 10, 3.8, 1.9),
            stroke("M11 7V13M15 4V13"),
            ring(17.8, 10, 3.8, 1.9),
        ),
    },
    {
        "name": "timer",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Stopwatch with a crown and angled hand for elapsed time",
        "shape": union(
            ring(12, 13.5, 8.5),
            stroke("M10 2.5H14M12 2.5V5M12 13.5L15 10M18 7.5L20 5.5"),
            circle(12, 13.5, 1.5),
        ),
    },
    {
        "name": "file",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Single document with a folded corner for a file",
        "shape": stroke("M5 3H14L19 8V21H5ZM14 3V8H19M9 12H15M9 16H13"),
    },
    {
        "name": "note_list",
        "category": "Arrangement & Piano Roll",
        "aliases": [],
        "description": "A musical note alongside three rows for the list of notes",
        "shape": union(
            circle(5, 16.5, 3), stroke("M7 16V5L10 6M14 6H21M14 12H21M14 18H21")
        ),
    },
    {
        "name": "note_history",
        "category": "Arrangement & Piano Roll",
        "aliases": [],
        "description": "A musical note inside a backward arrow for recently played notes",
        "shape": union(
            stroke("M3 5V10H8M3 10C5 0 20 0 21 11C22 21 9 25 4 17"),
            circle(11, 14.5, 2.5),
            stroke("M12.5 14V8L15 9"),
        ),
    },
    {
        "name": "follow_selection",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A centered target inside selection corners for following the selection",
        "shape": union(
            stroke("M3 8V3H8M16 3H21V8M21 16V21H16M8 21H3V16"),
            circle(12, 12, 3.75),
        ),
    },
    {
        "name": "auto_open",
        "category": "Application & GUI",
        "aliases": [],
        "description": "An arrow entering a panel for automatic opening on selection",
        "shape": union(stroke("M9 7V4H21V20H9V17M3 12H16M12 8L16 12L12 16")),
    },
    {
        "name": "zoom_actual_size",
        "category": "Application & GUI",
        "aliases": [],
        "description": "The ratio 1:1 for restoring UI or canvas zoom to 100%",
        "shape": union(
            stroke("M2.5 8L5.5 5V19M2.5 19H8.5M15.5 8L18.5 5V19M15.5 19H21.5", 2.2),
            circle(12, 9, 1.45),
            circle(12, 15, 1.45),
        ),
    },
    {
        "name": "theme_light",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A sun with eight rays for the light theme",
        "shape": union(
            ring(12, 12, 5.5),
            *(rotate(stroke("M12 2V4.5"), angle) for angle in range(0, 360, 45)),
        ),
    },
    {
        "name": "theme_dark",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A crescent moon for the dark theme",
        "shape": subtract(circle(12, 12, 9.5), circle(16, 8, 8.5)),
    },
    {
        "name": "density_compact",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Three closely spaced rows for compact controls",
        "shape": density_rows(4),
    },
    {
        "name": "density_standard",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Three evenly spaced rows for standard control spacing",
        "shape": density_rows(6),
    },
    {
        "name": "density_comfortable",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Three widely spaced rows for comfortable control spacing",
        "shape": density_rows(8),
    },
    {
        "name": "instrument_bass",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "A bass clef with two dots for low-register instruments",
        "shape": union(
            circle(5, 9, 2.5),
            stroke("M3.5 9C3.5 1.5 15 1.5 15 9C15 14 10 18 4 20.5", 2.4),
            circle(19.5, 6, 1.6),
            circle(19.5, 12, 1.6),
        ),
    },
    {
        "name": "instrument_lead",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "Three ascending notes for a melodic lead instrument",
        "shape": union(
            *(
                union(circle(x, y, 2.55), stroke(f"M{x + 1.55} {y}v-7"))
                for x, y in [(4, 19), (11, 14.5), (18, 10)]
            )
        ),
    },
    {
        "name": "instrument_drums",
        "category": "Synthesis & Generators",
        "aliases": [],
        "description": "A drum with a curved rim and tension rods for drum instruments",
        "shape": union(
            stroke("M3 7C3 2 21 2 21 7S3 12 3 7ZM3 7V17C3 22 21 22 21 17V7"),
            stroke("M8 10.5V20M16 10.5V20", 1.8),
        ),
    },
    {
        "name": "auto_arrange",
        "category": "Application & GUI",
        "aliases": [],
        "description": "Modules arranged by signal flow with a sparkle for the automatic action",
        "shape": union(
            patch_node(2, 2, 7, 7),
            patch_node(2, 15, 7, 7),
            patch_node(15, 2, 7, 7),
            stroke("M9 5.5H15M9 18.5H12V5.5", 1.8),
            shape(
                "M18.5 13L19.8 15.95L22.75 17.25L19.8 18.55L18.5 21.5L17.2 18.55L14.25 17.25L17.2 15.95Z"
            ),
        ),
    },
    {
        "name": "render_note",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A note with a chevron pointing into a waveform for rendering to audio",
        "shape": union(
            circle(3.8, 17.5, 2.6),
            line_v(5.4, 4, 13.5),
            stroke("M9 8.8L12.5 12L9 15.2", 1.8),
            line_v(16.1, 9, 6, 1.5),
            line_v(19.1, 5, 14, 1.5),
            line_v(22.1, 8, 8, 1.5),
        ),
    },
    {
        "name": "mixer_tap",
        "category": "Mixer & Routing",
        "aliases": [],
        "description": "A channel fader with a branch to a probe dot for a mixer tap",
        "shape": union(
            stroke("M7 3V12M7 18V21"),
            stroke_rect(2, 12, 10, 6, 2, 1.5),
            stroke("M7 7H18", 1.8),
            circle(18.75, 7, 3),
        ),
    },
    {
        "name": "analysis_overview",
        "category": "Meters & Visualizers",
        "aliases": [],
        "description": "A signal trace stacked above frequency bars for the analysis overview",
        "shape": union(
            stroke("M3 7H6L9 3L14 10L17 7H21"),
            *(
                line_v(x, top, 21 - top, 2.5)
                for x, top in [(4, 16), (9.33, 13), (14.67, 15), (20, 18)]
            ),
        ),
    },
    {
        "name": "waveform_time",
        "category": "Meters & Visualizers",
        "aliases": [],
        "description": "A tapered waveform crossed by a time cursor for time-domain analysis",
        "shape": union(
            stroke("M3 6V18M7 8V16M17 10V14M21 11V13"),
            line_v(12, 5, 17, 1.6),
            shape("M8.5 2H15.5V4L12 7.5L8.5 4Z"),
        ),
    },
    {
        "name": "audio_capture",
        "category": "Meters & Visualizers",
        "aliases": [],
        "description": "A waveform held by a pushpin for a retained take or reference",
        "shape": union(
            stroke("M3 15.5V17.5M7.5 14.5V18.5M12 11V21M16.5 14.5V18.5M21 15.5V17.5"),
            shape("M7.5 2H16.5V4H14V7L17 9.5V11.5H7V9.5L10 7V4H7.5Z"),
        ),
    },
    {
        "name": "sample_map",
        "category": "Arrangement & Piano Roll",
        "aliases": [],
        "description": "Two offset zones above a keyboard for mapping samples to keys",
        "shape": union(
            rect(2, 6.5, 8.5, 3, 0.8),
            rect(12, 2, 10, 3, 0.8),
            stroke_rect(2, 11.5, 20, 10.5, 1.8, 1),
            rect(6.8, 11.5, 3.6, 6),
            rect(13.6, 11.5, 3.6, 6),
            line_v(8.6, 17, 4, 1.3),
            line_v(15.4, 17, 4, 1.3),
        ),
    },
    {
        "name": "inspector",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A narrow panel with a selected row and two sliders for inspecting properties",
        "shape": union(
            stroke_rect(4, 2, 16, 20, 1.8, 2),
            rect(7.3, 5.3, 9.4, 3),
            line_h(7.3, 11.8, 9.4, 1.5),
            circle(14, 11.8, 1.8),
            line_h(7.3, 16.6, 9.4, 1.5),
            circle(10, 16.6, 1.8),
        ),
    },
    {
        "name": "detach_panel",
        "category": "Application & GUI",
        "aliases": [],
        "description": "An arrow from a parent frame to an outside pane for detaching a panel",
        "shape": union(
            stroke("M10 4H3V21H20V14"),
            rect(15.5, 2, 7, 6, 1),
            stroke("M6.5 17.5L13.5 10.5M8.5 10.5H13.5V15.5"),
        ),
    },
    {
        "name": "dock_panel",
        "category": "Application & GUI",
        "aliases": [],
        "description": "An arrow returning to a pane inside its parent frame for docking a panel",
        "shape": union(
            stroke("M10 4H3V21H20V14"),
            rect(6, 12.5, 7, 6, 1),
            stroke("M21 3L14 10M14 5V10H19"),
        ),
    },
    {
        "name": "panel_top",
        "category": "Application & GUI",
        "aliases": ["DOCK_TOP"],
        "description": "Window layout toggle with a highlighted top panel",
        "shape": union(
            stroke_rect(2, 3, 20, 18, 2.0, 2.0),
            rect(3, 4, 18, 5.5),
        ),
    },
    {
        "name": "move_panel",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A pane inside a frame with arrows towards all four edges for moving a panel",
        "shape": union(
            stroke_rect(2, 2, 20, 20, 2, 2),
            rect(10, 10, 4, 4, 0.5),
            shape("M12 5.5L14.5 8.4H9.5Z"),
            shape("M12 18.5L9.5 15.6H14.5Z"),
            shape("M5.5 12L8.4 9.5V14.5Z"),
            shape("M18.5 12L15.6 14.5V9.5Z"),
        ),
    },
    {
        "name": "overlay_panel",
        "category": "Application & GUI",
        "aliases": [],
        "description": "A side pane in front of an editor frame that continues behind it",
        "shape": union(
            subtract(
                stroke_rect(2, 5, 20, 14, 2, 2),
                rect(8.4, 1, 10.2, 22),
            ),
            rect(10, 2, 7, 20, 1),
        ),
    },
]


# Codepoints are a public API. Reordering the catalogue must not remap glyphs.
def validate_registry(icons, codepoints):
    by_name = {icon["name"]: icon for icon in icons}
    if len(by_name) != len(icons) or set(codepoints) != set(by_name):
        raise ValueError("Icon names must be unique and match the codepoint registry")
    for name, value in codepoints.items():
        if not isinstance(value, str) or not re.fullmatch(
            r"E[0-9A-F]{3}|F[0-8][0-9A-F]{2}", value
        ):
            raise ValueError(
                f"{name}: expected four uppercase hex digits in U+E000–U+F8FF"
            )
    if len(set(codepoints.values())) != len(icons):
        raise ValueError("Duplicate codepoint in registry")

    # Independent of generation so a rebuild cannot bless an incompatible edit.
    baseline = Path(__file__).with_name("icon-compatibility.txt")
    protected = set()
    for line in baseline.read_text(encoding="utf-8").splitlines():
        expected, name, *aliases = line.split()
        if name in protected or codepoints.get(name) != expected:
            raise ValueError(f"{name}: must retain original codepoint U+{expected}")
        protected.add(name)
        actual = set(by_name[name]["aliases"])
        missing = set(aliases) - actual
        if missing:
            raise ValueError(f"{name}: missing aliases {sorted(missing)}")
        if actual - set(aliases):
            raise ValueError(f"{name}: add new aliases to {baseline.name}")
    if protected != set(by_name):
        raise ValueError(
            f"Add new icons to {baseline.name}: {sorted(set(by_name) - protected)}"
        )


CODEPOINTS = json.loads(
    (
        Path(__file__).resolve().parent.parent / "assets/icons/codepoints.json"
    ).read_text()
)
validate_registry(ICONS, CODEPOINTS)
for icon in ICONS:
    icon["svg_path"] = svg_path(icon["shape"])
    icon["codepoint"] = int(CODEPOINTS[icon["name"]], 16)
    icon["unicode_hex"] = CODEPOINTS[icon["name"]]
