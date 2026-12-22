# Full icon review, 2026-12-22

All 418 icons were reviewed at large scale and at 16 and 24 px. No icons,
names, aliases or codepoints were added or removed. The version is 1.419,
so from this release it no longer matches the icon count.

## Shared geometry

`stroke()` expanded centerlines at canvas scale, where Skia's curve tolerance
left arcs up to 0.24 units out of round. It now works at 64 times the canvas
scale. `sample_curve_ribbon()` joined its samples with straight lines. It now
uses cubic segments with shared tangents. Together these changes round off
`power`, `refresh`, `midi_cc`, `univibe`, the filter curves and the sine
waves without altering their design.

## Drawing defects

| Icon | Change |
|---|---|
| natural | Crossbars end flush with the stems |
| note, note_double, dotted_note, legato, ghost_notes | Stems meet the right edge of the head without a notch |
| input_monitor_off | Headband ends inside the cup walls |
| fm_operator, compressor | Shaft no longer passes through the arrow tip |
| turing_machine | Return arrow has clear space around it |

## New shapes for easily confused or unclear icons

| Icon | Distinguishing feature |
|---|---|
| project, project_new | Waveform bars instead of the text lines in file |
| auto_arrange | Sparkle and a different layout from mod_graph |
| latency | Two offset pulses instead of the loop_forward arrow |
| quantize | Note blocks pulled to grid lines, unlike loop_ping_pong |
| follow_selection | Selection corners instead of the midi_learn reticle |
| direct_out | Channel fader instead of the signal_source module |
| sample_rate | Impulses on both sides of a zero axis, unlike velocity |
| mono | Signal line through the ring, unlike checkbox_blank_circle |
| tie | Arc above two heads with downward stems |
| chord | Separate oval noteheads and a longer free stem |
| true_peak | Open ceiling with only the peak passing through |
| lufs | Letters LU above a scale with a target marker |
| goniometer | Diamond vectorscope with a phase cloud |
| kinetic_modulator | Ball on a decaying bounce path |
| mpe | Three separate touches with curves that never cross |

`am_formant` is taller and `correlation` and `humanize` are centered.
`add`, `subtract` and `close` have rounded ends like the related arrows.

## Checks

Chrome on Linux displayed the redrawn icons from the TTF at 16, 20, 24 and
32 CSS pixels at 1×, 1.5× and 2× on light and dark backgrounds, with SVG at
24 px alongside. Every icon whose ink changed by more than 1% was also shown
at 16 px in normal, selected and inactive buttons at the same densities and
compared with its previous shape in Cairo. The clean build, font verification
and all 30 geometry tests passed.

The similarity screen flags the same pairs as version 1.418. The pairs that
involve an icon with changed geometry stay as they are:

- `input_monitor` / `input_monitor_off` share the headphones. Solid cups with
  an arrow and open cups with a minus sign separate the states.
- `midi_in` / `midi_out` share the connector and differ in arrow direction.
- `solo_active` / `mute_active` share the filled button. The cut-out S and M
  separate them.

Codex reviewed the changes before commit. Its findings led to the block
positions in `quantize`, the shorter stem in `chord`, curve sampling that
stays inside the requested interval and the button states above.
