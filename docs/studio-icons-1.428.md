# Studio icon review, 2026-12-23

Studio needed a distinct icon for each tool on the collapsed stripes, in panel
headers and in detached windows. These ten glyphs have no previous versions.

| Code | Name | Distinguishing feature |
|---|---|---|
| E1A2 | render_note | Note and chevron pointing into a short waveform |
| E1A3 | mixer_tap | Fader with a branch to a probe dot |
| E1A4 | analysis_overview | Trace above frequency bars |
| E1A5 | waveform_time | Tapered waveform crossed by a playhead |
| E1A6 | audio_capture | Pushpin through a waveform |
| E1A7 | sample_map | Two offset zones above a keyboard |
| E1A8 | inspector | Selected row above two sliders in a narrow panel |
| E1A9 | detach_panel | Arrow out to a pane outside the frame |
| E1AA | dock_panel | Arrow in to a pane inside the frame |
| E1AB | panel_top | Top counterpart to panel_bottom |

Codex and agy reviewed the first version. The review led to a clearer chevron
in render_note, more clearance around the inspector sliders, wider black keys
and zone gaps in sample_map, a deeper playhead in waveform_time and matching
proportions for detach_panel and dock_panel. The pushpin in audio_capture got a
narrower waist. A separate tilted pushpin was tried and rejected because it was
unreadable at 16 px.

Chrome on Linux displayed SVG and TTF pairs at 16, 20, 24 and 32 CSS pixels
at 1×, 1.5× and 2× on light and dark backgrounds, with selected buttons at
24 px and inactive icons at 32 px. All 30 geometry tests and 3,424 raster
comparisons passed. No new glyph triggers the similarity warning. The icons
have not yet been reviewed inside Studio.
