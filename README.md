# Pertylizer Font

<!-- badges -->
[![Build status](https://github.com/pertyjons/pertylizer-font/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/pertyjons/pertylizer-font/actions/workflows/check.yml)
[![Font version 1.430](https://img.shields.io/badge/version-1.430-90baff)](https://github.com/pertyjons/pertylizer-font/releases/latest)
[![430 icons](https://img.shields.io/badge/icons-430-62cfa8)](https://pertyjons.github.io/pertylizer-font/)
<!-- end badges -->

Pertylizer Font was created primarily for [Pertylizer](https://github.com/pertyjons/pertylizer),
a modular audio workstation written in Rust. You can also use its <!-- count -->430<!-- end count -->
monochrome icons in other audio applications, synthesizers and plug-ins as a TrueType font or individual SVGs.

![Transport, synthesis, mixing and effects icons with the Amiga and Commodore emblems](assets/sample.svg)

**[Browse the catalogue](https://pertyjons.github.io/pertylizer-font/)** · [Download TTF](https://github.com/pertyjons/pertylizer-font/releases/latest/download/pertylizer-font.ttf) · [Download SVGs](https://github.com/pertyjons/pertylizer-font/releases/latest/download/pertylizer-font-svg.zip) · [Codepoints](assets/icons/codepoints.json) · [Usage](#use-the-font) · [License and brand marks](#license)

**Offline catalogue** — Download [catalogue.html](catalogue.html) and open the saved
file in a browser. On GitHub, use **Download raw file**. Search, switch themes and
compare sizes offline. Click an icon to copy it. If the browser blocks clipboard access,
copy the selected character from the dialog.

In this README, use **Ctrl+F** or **⌘F** to search by name, alias or codepoint.

<!-- icons -->

## Synthesis & Generators

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![additive](assets/icons/src/additive.svg) | `additive` | `U+E005` | `MUSIC` |
| ![am](assets/icons/src/am.svg) | `am` | `U+E13D` | `AMP_MOD` |
| ![am formant](assets/icons/src/am_formant.svg) | `am_formant` | `U+E117` | — |
| ![audio input](assets/icons/src/audio_input.svg) | `audio_input` | `U+E009` | `MIC` |
| ![audio script](assets/icons/src/audio_script.svg) | `audio_script` | `U+E0D6` | — |
| ![body resonance](assets/icons/src/body_resonance.svg) | `body_resonance` | `U+E0CF` | — |
| ![chaotic osc](assets/icons/src/chaotic_osc.svg) | `chaotic_osc` | `U+E112` | `ATTRACTOR` |
| ![fm](assets/icons/src/fm.svg) | `fm` | `U+E13C` | `FREQ_MOD` |
| ![fm operator](assets/icons/src/fm_operator.svg) | `fm_operator` | `U+E00A` | `FM_SYNTH` |
| ![fof](assets/icons/src/fof.svg) | `fof` | `U+E11E` | `FOF_SYNTH` |
| ![fractal osc](assets/icons/src/fractal_osc.svg) | `fractal_osc` | `U+E008` | `SEEDLING` |
| ![granular](assets/icons/src/granular.svg) | `granular` | `U+E007` | `RHYTHM` |
| ![instrument bass](assets/icons/src/instrument_bass.svg) | `instrument_bass` | `U+E19E` | — |
| ![instrument drums](assets/icons/src/instrument_drums.svg) | `instrument_drums` | `U+E1A0` | — |
| ![instrument lead](assets/icons/src/instrument_lead.svg) | `instrument_lead` | `U+E19F` | — |
| ![la synth](assets/icons/src/la_synth.svg) | `la_synth` | `U+E10F` | `LINEAR_ARITHMETIC` |
| ![loop forward](assets/icons/src/loop_forward.svg) | `loop_forward` | `U+E182` | `FORWARD_LOOP` |
| ![loop reverse](assets/icons/src/loop_reverse.svg) | `loop_reverse` | `U+E183` | `REVERSE_LOOP` |
| ![math oscillator](assets/icons/src/math_oscillator.svg) | `math_oscillator` | `U+E001` | `FUNCTION` |
| ![mechanical noise](assets/icons/src/mechanical_noise.svg) | `mechanical_noise` | `U+E00C` | `WRENCH`, `GEAR_NOISE` |
| ![modal resonator](assets/icons/src/modal_resonator.svg) | `modal_resonator` | `U+E0CE` | — |
| ![monophony](assets/icons/src/monophony.svg) | `monophony` | `U+E143` | `MONO_MODE` |
| ![noise](assets/icons/src/noise.svg) | `noise` | `U+E003` | `SIGNAL_WIFI` |
| ![oscillator](assets/icons/src/oscillator.svg) | `oscillator` | `U+E000` | `MUSIC_2` |
| ![pad synth](assets/icons/src/pad_synth.svg) | `pad_synth` | `U+E116` | `PADSYNTH` |
| ![phase modulation](assets/icons/src/phase_modulation.svg) | `phase_modulation` | `U+E13F` | `PM_SYNTH` |
| ![physical modeling](assets/icons/src/physical_modeling.svg) | `physical_modeling` | `U+E00B` | `RESONATOR` |
| ![polyphony](assets/icons/src/polyphony.svg) | `polyphony` | `U+E142` | `POLY_MODE` |
| ![sampler](assets/icons/src/sampler.svg) | `sampler` | `U+E006` | `SAMPLE` |
| ![sid oscillator](assets/icons/src/sid_oscillator.svg) | `sid_oscillator` | `U+E11F` | `SID_CHIP`, `CHIPTUNE` |
| ![sub oscillator](assets/icons/src/sub_oscillator.svg) | `sub_oscillator` | `U+E002` | `VOLUME_DOWN` |
| ![synth module](assets/icons/src/synth_module.svg) | `synth_module` | `U+E0CC` | — |
| ![unison](assets/icons/src/unison.svg) | `unison` | `U+E0F3` | `VOICE_STACK`, `DETUNE_VOICES` |
| ![vocal tract](assets/icons/src/vocal_tract.svg) | `vocal_tract` | `U+E11D` | `ARTICULATORY` |
| ![voice count](assets/icons/src/voice_count.svg) | `voice_count` | `U+E174` | `ACTIVE_VOICES` |
| ![voice synth](assets/icons/src/voice_synth.svg) | `voice_synth` | `U+E11C` | `SPEECH_SYNTH` |
| ![wavetable](assets/icons/src/wavetable.svg) | `wavetable` | `U+E004` | `BAR_CHART` |

## Waveforms

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![osc sync soft](assets/icons/src/osc_sync_soft.svg) | `osc_sync_soft` | `U+E140` | `SOFT_SYNC` |
| ![pwm](assets/icons/src/pwm.svg) | `pwm` | `U+E13E` | `PULSE_WIDTH_MOD` |
| ![rectifier](assets/icons/src/rectifier.svg) | `rectifier` | `U+E188` | `FULL_WAVE_RECTIFIER` |
| ![wave morph](assets/icons/src/wave_morph.svg) | `wave_morph` | `U+E141` | `MORPH_WAVE` |
| ![wave noise](assets/icons/src/wave_noise.svg) | `wave_noise` | `U+E012` | `RANDOM_WAVE` |
| ![wave pulse](assets/icons/src/wave_pulse.svg) | `wave_pulse` | `U+E011` | `PULSE_WAVE` |
| ![wave saw](assets/icons/src/wave_saw.svg) | `wave_saw` | `U+E00E` | `SAWTOOTH` |
| ![wave saw down](assets/icons/src/wave_saw_down.svg) | `wave_saw_down` | `U+E0F5` | `RAMP_DOWN`, `SAW_DOWN` |
| ![wave sine](assets/icons/src/wave_sine.svg) | `wave_sine` | `U+E00D` | `SINE` |
| ![wave square](assets/icons/src/wave_square.svg) | `wave_square` | `U+E00F` | `SQUARE` |
| ![wave supersaw](assets/icons/src/wave_supersaw.svg) | `wave_supersaw` | `U+E0F6` | `SUPERSAW` |
| ![wave sync](assets/icons/src/wave_sync.svg) | `wave_sync` | `U+E013` | `HARD_SYNC` |
| ![wave triangle](assets/icons/src/wave_triangle.svg) | `wave_triangle` | `U+E010` | `TRIANGLE` |

## Filters & EQ

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![crossover splitter](assets/icons/src/crossover_splitter.svg) | `crossover_splitter` | `U+E11A` | `CROSSOVER` |
| ![eq](assets/icons/src/eq.svg) | `eq` | `U+E01B` | `EQUALIZER_2` |
| ![eq band](assets/icons/src/eq_band.svg) | `eq_band` | `U+E01C` | `BELL_CURVE` |
| ![filter](assets/icons/src/filter.svg) | `filter` | `U+E014` | `VCF` |
| ![filter allpass](assets/icons/src/filter_allpass.svg) | `filter_allpass` | `U+E187` | `ALL_PASS`, `ALLPASS` |
| ![filter bandpass](assets/icons/src/filter_bandpass.svg) | `filter_bandpass` | `U+E017` | `BANDPASS` |
| ![filter comb](assets/icons/src/filter_comb.svg) | `filter_comb` | `U+E019` | `COMB` |
| ![filter high shelf](assets/icons/src/filter_high_shelf.svg) | `filter_high_shelf` | `U+E0FA` | `HIGH_SHELF` |
| ![filter highpass](assets/icons/src/filter_highpass.svg) | `filter_highpass` | `U+E016` | `HIGHPASS` |
| ![filter ladder](assets/icons/src/filter_ladder.svg) | `filter_ladder` | `U+E01A` | `LADDER` |
| ![filter low shelf](assets/icons/src/filter_low_shelf.svg) | `filter_low_shelf` | `U+E0F9` | `LOW_SHELF` |
| ![filter lowpass](assets/icons/src/filter_lowpass.svg) | `filter_lowpass` | `U+E015` | `LOWPASS` |
| ![filter notch](assets/icons/src/filter_notch.svg) | `filter_notch` | `U+E018` | `NOTCH` |
| ![formant filter](assets/icons/src/formant_filter.svg) | `formant_filter` | `U+E113` | `VOWEL_FILTER` |
| ![tilt eq](assets/icons/src/tilt_eq.svg) | `tilt_eq` | `U+E118` | `FILTER_TILT` |

## Dynamics & Level Shaping

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![amplifier](assets/icons/src/amplifier.svg) | `amplifier` | `U+E022` | `VOLUME_UP`, `VCA` |
| ![clipper](assets/icons/src/clipper.svg) | `clipper` | `U+E021` | `SATURATION_CLIP` |
| ![compressor](assets/icons/src/compressor.svg) | `compressor` | `U+E01D` | `DASHBOARD` |
| ![de esser](assets/icons/src/de_esser.svg) | `de_esser` | `U+E024` | `SIBILANCE` |
| ![expander](assets/icons/src/expander.svg) | `expander` | `U+E020` | `DYNAMIC_EXPANDER` |
| ![gate](assets/icons/src/gate.svg) | `gate` | `U+E01F` | `NOISE_GATE` |
| ![limiter](assets/icons/src/limiter.svg) | `limiter` | `U+E01E` | `BRICKWALL`, `LIMIT` |
| ![mid side](assets/icons/src/mid_side.svg) | `mid_side` | `U+E025` | `MS_MATRIX` |
| ![multiband compressor](assets/icons/src/multiband_compressor.svg) | `multiband_compressor` | `U+E189` | `MULTIBAND_COMPRESSION` |
| ![transient shaper](assets/icons/src/transient_shaper.svg) | `transient_shaper` | `U+E023` | `TRANSIENT` |
| ![wavefolder](assets/icons/src/wavefolder.svg) | `wavefolder` | `U+E0F7` | `WAVE_FOLD`, `FOLD` |
| ![waveshaper](assets/icons/src/waveshaper.svg) | `waveshaper` | `U+E0D3` | — |

## Modulation & Logic

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![aftertouch](assets/icons/src/aftertouch.svg) | `aftertouch` | `U+E133` | `CHANNEL_PRESSURE`, `KEY_PRESSURE` |
| ![attenuverter](assets/icons/src/attenuverter.svg) | `attenuverter` | `U+E138` | `BIPOLAR_GAIN` |
| ![clock divider](assets/icons/src/clock_divider.svg) | `clock_divider` | `U+E13B` | `CLK_DIV` |
| ![control script](assets/icons/src/control_script.svg) | `control_script` | `U+E0D5` | — |
| ![drift generator](assets/icons/src/drift_generator.svg) | `drift_generator` | `U+E111` | `DRIFT` |
| ![envelope](assets/icons/src/envelope.svg) | `envelope` | `U+E027` | `LINE_CHART`, `ADSR` |
| ![envelope follower](assets/icons/src/envelope_follower.svg) | `envelope_follower` | `U+E028` | `FOLLOWER` |
| ![euclidean](assets/icons/src/euclidean.svg) | `euclidean` | `U+E02E` | `RECORD_CIRCLE`, `EUCLIDEAN_RHYTHM` |
| ![feedback](assets/icons/src/feedback.svg) | `feedback` | `U+E137` | `FEEDBACK_LOOP` |
| ![frequency shifter](assets/icons/src/frequency_shifter.svg) | `frequency_shifter` | `U+E030` | `SHUFFLE`, `BODE_SHIFTER` |
| ![keyboard panner](assets/icons/src/keyboard_panner.svg) | `keyboard_panner` | `U+E032` | `KEY_PAN` |
| ![keytrack](assets/icons/src/keytrack.svg) | `keytrack` | `U+E0FD` | `KEY_TRACK`, `KEYBOARD_TRACK` |
| ![kinetic modulator](assets/icons/src/kinetic_modulator.svg) | `kinetic_modulator` | `U+E02D` | `SPEED_UP`, `PHYSICS_MOD` |
| ![lfo](assets/icons/src/lfo.svg) | `lfo` | `U+E026` | `PULSE`, `MODULATOR` |
| ![macro](assets/icons/src/macro.svg) | `macro` | `U+E0FE` | `MACRO_KNOB` |
| ![mod graph](assets/icons/src/mod_graph.svg) | `mod_graph` | `U+E0D7` | — |
| ![mod matrix](assets/icons/src/mod_matrix.svg) | `mod_matrix` | `U+E02A` | `PATCH_MATRIX` |
| ![mod wheel](assets/icons/src/mod_wheel.svg) | `mod_wheel` | `U+E132` | `MODULATION_WHEEL` |
| ![modulation destination](assets/icons/src/modulation_destination.svg) | `modulation_destination` | `U+E0B6` | — |
| ![modulation source](assets/icons/src/modulation_source.svg) | `modulation_source` | `U+E0B5` | — |
| ![mseg](assets/icons/src/mseg.svg) | `mseg` | `U+E029` | `NODE_TREE`, `MOD_ENVELOPE` |
| ![pitch bend](assets/icons/src/pitch_bend.svg) | `pitch_bend` | `U+E131` | `BEND_WHEEL` |
| ![portamento](assets/icons/src/portamento.svg) | `portamento` | `U+E0F2` | `GLIDE`, `SLEW` |
| ![probability](assets/icons/src/probability.svg) | `probability` | `U+E12F` | `CHANCE`, `NOTE_PROBABILITY` |
| ![random gates](assets/icons/src/random_gates.svg) | `random_gates` | `U+E02F` | `MAGIC`, `BERNOULLI` |
| ![randomize](assets/icons/src/randomize.svg) | `randomize` | `U+E16C` | `RANDOMIZE_PATCH` |
| ![retrigger](assets/icons/src/retrigger.svg) | `retrigger` | `U+E0FC` | `KEY_SYNC`, `PHASE_RESET` |
| ![ring mod](assets/icons/src/ring_mod.svg) | `ring_mod` | `U+E02C` | `SWAP`, `FOUR_QUADRANT` |
| ![sample and hold](assets/icons/src/sample_and_hold.svg) | `sample_and_hold` | `U+E02B` | `SH_MODULATOR` |
| ![trigger](assets/icons/src/trigger.svg) | `trigger` | `U+E13A` | `TRIG_PULSE` |
| ![turing machine](assets/icons/src/turing_machine.svg) | `turing_machine` | `U+E031` | `SHIFT_REGISTER` |
| ![utility](assets/icons/src/utility.svg) | `utility` | `U+E0D9` | — |

## Audio Effects

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![bbd delay](assets/icons/src/bbd_delay.svg) | `bbd_delay` | `U+E034` | `DISC`, `ANALOG_DELAY` |
| ![bitcrusher](assets/icons/src/bitcrusher.svg) | `bitcrusher` | `U+E03D` | `SAMPLE_REDUCER` |
| ![chorus](assets/icons/src/chorus.svg) | `chorus` | `U+E038` | `ENSEMBLE`, `DETUNE` |
| ![convolver](assets/icons/src/convolver.svg) | `convolver` | `U+E0CD` | `CONVOLUTION` |
| ![delay](assets/icons/src/delay.svg) | `delay` | `U+E033` | `ECHO`, `ECHO_DELAY` |
| ![distortion](assets/icons/src/distortion.svg) | `distortion` | `U+E03C` | `FIRE`, `DRIVE`, `OVERDRIVE` |
| ![effect active](assets/icons/src/effect_active.svg) | `effect_active` | `U+E0CA` | — |
| ![effect bypass](assets/icons/src/effect_bypass.svg) | `effect_bypass` | `U+E0CB` | `BYPASS` |
| ![effect chain](assets/icons/src/effect_chain.svg) | `effect_chain` | `U+E042` | `FLASHLIGHT`, `FX_CHAIN` |
| ![effects](assets/icons/src/effects.svg) | `effects` | `U+E0D8` | `FX` |
| ![ensemble chorus](assets/icons/src/ensemble_chorus.svg) | `ensemble_chorus` | `U+E0D4` | — |
| ![flanger](assets/icons/src/flanger.svg) | `flanger` | `U+E039` | `TORNADO`, `JET_FLANGER` |
| ![fooglers](assets/icons/src/fooglers.svg) | `fooglers` | `U+E114` | — |
| ![freeze](assets/icons/src/freeze.svg) | `freeze` | `U+E0F8` | `AUDIO_FREEZE`, `TRACK_FREEZE` |
| ![granular fx](assets/icons/src/granular_fx.svg) | `granular_fx` | `U+E121` | `GRANULATOR` |
| ![phase vocoder](assets/icons/src/phase_vocoder.svg) | `phase_vocoder` | `U+E03E` | `MICROSCOPE`, `SPECTRAL_VOCODER` |
| ![phaser](assets/icons/src/phaser.svg) | `phaser` | `U+E03A` | `LOOP_LEFT`, `PHASE_SHIFTER` |
| ![pitch shifter](assets/icons/src/pitch_shifter.svg) | `pitch_shifter` | `U+E040` | `TRANSPOSE` |
| ![reverb](assets/icons/src/reverb.svg) | `reverb` | `U+E035` | `SURROUND_SOUND` |
| ![reverse gate reverb](assets/icons/src/reverse_gate_reverb.svg) | `reverse_gate_reverb` | `U+E037` | `GATED_REVERB` |
| ![shimmer reverb](assets/icons/src/shimmer_reverb.svg) | `shimmer_reverb` | `U+E036` | `SPARKLING`, `SHIMMER` |
| ![spectral blur](assets/icons/src/spectral_blur.svg) | `spectral_blur` | `U+E03F` | `BLUR_OFF`, `DIFFUSION` |
| ![stereo widener](assets/icons/src/stereo_widener.svg) | `stereo_widener` | `U+E041` | `STEREO_WIDTH` |
| ![tape](assets/icons/src/tape.svg) | `tape` | `U+E100` | `TAPE_DELAY`, `TAPE_SATURATION` |
| ![tremolo](assets/icons/src/tremolo.svg) | `tremolo` | `U+E03B` | `AM_MOD` |
| ![univibe](assets/icons/src/univibe.svg) | `univibe` | `U+E119` | `OPTICAL_VIBE` |
| ![vibrato](assets/icons/src/vibrato.svg) | `vibrato` | `U+E0FF` | `FM_VIBRATO`, `PITCH_MOD` |
| ![vocoder](assets/icons/src/vocoder.svg) | `vocoder` | `U+E11B` | `CHANNEL_VOCODER` |
| ![wet dry](assets/icons/src/wet_dry.svg) | `wet_dry` | `U+E101` | `MIX_BLEND`, `DRY_WET` |

## Mixer & Routing

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![audio audible](assets/icons/src/audio_audible.svg) | `audio_audible` | `U+E0E0` | — |
| ![audio muted](assets/icons/src/audio_muted.svg) | `audio_muted` | `U+E0E8` | `VOLUME_MUTE`, `SPEAKER_OFF` |
| ![bus track](assets/icons/src/bus_track.svg) | `bus_track` | `U+E04A` | `GROUP_BUS` |
| ![cable add](assets/icons/src/cable_add.svg) | `cable_add` | `U+E135` | `ADD_CABLE` |
| ![cable remove](assets/icons/src/cable_remove.svg) | `cable_remove` | `U+E136` | `REMOVE_CABLE` |
| ![cue](assets/icons/src/cue.svg) | `cue` | `U+E158` | `PFL`, `CUE_BUS` |
| ![direct out](assets/icons/src/direct_out.svg) | `direct_out` | `U+E159` | `CHANNEL_OUT` |
| ![dual mono](assets/icons/src/dual_mono.svg) | `dual_mono` | `U+E184` | `DUAL_MONO_CHANNELS` |
| ![fader](assets/icons/src/fader.svg) | `fader` | `U+E044` | `CHANNEL_FADER` |
| ![gain](assets/icons/src/gain.svg) | `gain` | `U+E155` | `PREAMP`, `TRIM_GAIN` |
| ![invert phase](assets/icons/src/invert_phase.svg) | `invert_phase` | `U+E04E` | `PHASE_FLIP` |
| ![master track](assets/icons/src/master_track.svg) | `master_track` | `U+E04B` | `MASTER_BUS` |
| ![mixer](assets/icons/src/mixer.svg) | `mixer` | `U+E043` | `EQUALIZER`, `CONSOLE` |
| ![mixer tap](assets/icons/src/mixer_tap.svg) | `mixer_tap` | `U+E1A3` | — |
| ![mono](assets/icons/src/mono.svg) | `mono` | `U+E0EA` | `MONO_CHANNEL` |
| ![mute](assets/icons/src/mute.svg) | `mute` | `U+E047` | `MUTE_BUTTON` |
| ![mute active](assets/icons/src/mute_active.svg) | `mute_active` | `U+E0E7` | — |
| ![pan](assets/icons/src/pan.svg) | `pan` | `U+E045` | `BALANCE` |
| ![patch cable](assets/icons/src/patch_cable.svg) | `patch_cable` | `U+E134` | — |
| ![post fader](assets/icons/src/post_fader.svg) | `post_fader` | `U+E154` | `POST_SEND` |
| ![pre fader](assets/icons/src/pre_fader.svg) | `pre_fader` | `U+E153` | `PRE_SEND` |
| ![record arm](assets/icons/src/record_arm.svg) | `record_arm` | `U+E0E9` | `ARM_TRACK`, `REC_ARM` |
| ![return](assets/icons/src/return.svg) | `return` | `U+E049` | `AUX_RETURN` |
| ![routing](assets/icons/src/routing.svg) | `routing` | `U+E04C` | — |
| ![routing internal](assets/icons/src/routing_internal.svg) | `routing_internal` | `U+E0E1` | — |
| ![send](assets/icons/src/send.svg) | `send` | `U+E048` | `AUX_SEND` |
| ![sidechain](assets/icons/src/sidechain.svg) | `sidechain` | `U+E04D` | `SIDECHAIN_INPUT` |
| ![solo](assets/icons/src/solo.svg) | `solo` | `U+E046` | `SOLO_BUTTON` |
| ![solo active](assets/icons/src/solo_active.svg) | `solo_active` | `U+E0DF` | — |
| ![solo safe](assets/icons/src/solo_safe.svg) | `solo_safe` | `U+E157` | — |
| ![spatial panner](assets/icons/src/spatial_panner.svg) | `spatial_panner` | `U+E120` | `BINAURAL_PANNER`, `PANNER_3D` |
| ![stem export](assets/icons/src/stem_export.svg) | `stem_export` | `U+E186` | `EXPORT_STEMS` |
| ![stereo](assets/icons/src/stereo.svg) | `stereo` | `U+E0EB` | `STEREO_CHANNEL` |
| ![stereo output](assets/icons/src/stereo_output.svg) | `stereo_output` | `U+E04F` | `SPEAKER` |
| ![stereo swap](assets/icons/src/stereo_swap.svg) | `stereo_swap` | `U+E185` | `SWAP_CHANNELS` |
| ![vector mixer](assets/icons/src/vector_mixer.svg) | `vector_mixer` | `U+E10E` | `XY_MIXER` |

## I/O & Hardware

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![cv](assets/icons/src/cv.svg) | `cv` | `U+E139` | `CONTROL_VOLTAGE` |
| ![headphones](assets/icons/src/headphones.svg) | `headphones` | `U+E054` | `CANS` |
| ![input monitor](assets/icons/src/input_monitor.svg) | `input_monitor` | `U+E0E3` | — |
| ![input monitor off](assets/icons/src/input_monitor_off.svg) | `input_monitor_off` | `U+E0E4` | — |
| ![jack quarter inch](assets/icons/src/jack_quarter_inch.svg) | `jack_quarter_inch` | `U+E050` | `PHONE_JACK`, `AUDIO_PLUG` |
| ![mcp connection](assets/icons/src/mcp_connection.svg) | `mcp_connection` | `U+E0C7` | — |
| ![mcp connection off](assets/icons/src/mcp_connection_off.svg) | `mcp_connection_off` | `U+E0C8` | — |
| ![microphone](assets/icons/src/microphone.svg) | `microphone` | `U+E055` | `CONDENSER_MIC` |
| ![midi cc](assets/icons/src/midi_cc.svg) | `midi_cc` | `U+E161` | `CONTROL_CHANGE` |
| ![midi channel](assets/icons/src/midi_channel.svg) | `midi_channel` | `U+E162` | `MIDI_CH` |
| ![midi clock](assets/icons/src/midi_clock.svg) | `midi_clock` | `U+E164` | `CLOCK_SYNC` |
| ![midi connection](assets/icons/src/midi_connection.svg) | `midi_connection` | `U+E0E5` | — |
| ![midi din](assets/icons/src/midi_din.svg) | `midi_din` | `U+E052` | `DIN_5` |
| ![midi in](assets/icons/src/midi_in.svg) | `midi_in` | `U+E180` | `MIDI_INPUT` |
| ![midi learn](assets/icons/src/midi_learn.svg) | `midi_learn` | `U+E160` | `MIDI_MAP` |
| ![midi out](assets/icons/src/midi_out.svg) | `midi_out` | `U+E181` | `MIDI_OUTPUT` |
| ![mpe](assets/icons/src/mpe.svg) | `mpe` | `U+E163` | `POLY_EXPRESSION` |
| ![osc connection](assets/icons/src/osc_connection.svg) | `osc_connection` | `U+E0B7` | `OPEN_SOUND_CONTROL` |
| ![osc connection off](assets/icons/src/osc_connection_off.svg) | `osc_connection_off` | `U+E0B8` | — |
| ![signal sink](assets/icons/src/signal_sink.svg) | `signal_sink` | `U+E0BB` | — |
| ![signal source](assets/icons/src/signal_source.svg) | `signal_source` | `U+E0BA` | — |
| ![sustain pedal](assets/icons/src/sustain_pedal.svg) | `sustain_pedal` | `U+E165` | `DAMPER_PEDAL` |
| ![usb midi](assets/icons/src/usb_midi.svg) | `usb_midi` | `U+E053` | `USB_DEVICE` |
| ![xlr](assets/icons/src/xlr.svg) | `xlr` | `U+E051` | `XLR_CONNECTOR` |

## Transport & Sequencer

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![clip launch](assets/icons/src/clip_launch.svg) | `clip_launch` | `U+E178` | `LAUNCH_CLIP` |
| ![clip stop](assets/icons/src/clip_stop.svg) | `clip_stop` | `U+E179` | `STOP_CLIP` |
| ![count in](assets/icons/src/count_in.svg) | `count_in` | `U+E128` | `PRE_ROLL` |
| ![fast forward](assets/icons/src/fast_forward.svg) | `fast_forward` | `U+E05B` | `FFWD` |
| ![follow playhead](assets/icons/src/follow_playhead.svg) | `follow_playhead` | `U+E129` | `AUTO_SCROLL` |
| ![loop end](assets/icons/src/loop_end.svg) | `loop_end` | `U+E12D` | `LOOP_OUT` |
| ![loop ping pong](assets/icons/src/loop_ping_pong.svg) | `loop_ping_pong` | `U+E147` | `PING_PONG_LOOP` |
| ![loop record](assets/icons/src/loop_record.svg) | `loop_record` | `U+E17A` | `RECORD_LOOP` |
| ![loop start](assets/icons/src/loop_start.svg) | `loop_start` | `U+E12C` | `LOOP_IN` |
| ![metronome](assets/icons/src/metronome.svg) | `metronome` | `U+E060` | `CLICK` |
| ![next phrase](assets/icons/src/next_phrase.svg) | `next_phrase` | `U+E12B` | — |
| ![one shot](assets/icons/src/one_shot.svg) | `one_shot` | `U+E148` | `PLAY_ONCE` |
| ![overdub](assets/icons/src/overdub.svg) | `overdub` | `U+E126` | `RECORD_OVERDUB` |
| ![panic](assets/icons/src/panic.svg) | `panic` | `U+E0B4` | `ALL_SOUND_OFF` |
| ![pause](assets/icons/src/pause.svg) | `pause` | `U+E057` | `TRANSPORT_PAUSE` |
| ![play](assets/icons/src/play.svg) | `play` | `U+E056` | `TRANSPORT_PLAY` |
| ![play pause](assets/icons/src/play_pause.svg) | `play_pause` | `U+E177` | `TOGGLE_PLAYBACK` |
| ![previous phrase](assets/icons/src/previous_phrase.svg) | `previous_phrase` | `U+E12A` | `PREV_PHRASE` |
| ![punch in](assets/icons/src/punch_in.svg) | `punch_in` | `U+E062` | `PUNCH_REC_IN` |
| ![punch out](assets/icons/src/punch_out.svg) | `punch_out` | `U+E063` | `PUNCH_REC_OUT` |
| ![record](assets/icons/src/record.svg) | `record` | `U+E059` | `TRANSPORT_RECORD` |
| ![record replace](assets/icons/src/record_replace.svg) | `record_replace` | `U+E127` | `OVERWRITE_RECORD` |
| ![repeat](assets/icons/src/repeat.svg) | `repeat` | `U+E05E` | `LOOP` |
| ![rewind](assets/icons/src/rewind.svg) | `rewind` | `U+E05A` | `FAST_REWIND` |
| ![sequencer](assets/icons/src/sequencer.svg) | `sequencer` | `U+E0DA` | — |
| ![skip back](assets/icons/src/skip_back.svg) | `skip_back` | `U+E05C` | `RETURN_TO_ZERO` |
| ![skip forward](assets/icons/src/skip_forward.svg) | `skip_forward` | `U+E05D` | `JUMP_TO_END` |
| ![speed](assets/icons/src/speed.svg) | `speed` | `U+E05F` | `BPM`, `TEMPO` |
| ![stop](assets/icons/src/stop.svg) | `stop` | `U+E058` | `TRANSPORT_STOP` |
| ![tap tempo](assets/icons/src/tap_tempo.svg) | `tap_tempo` | `U+E061` | `TAP` |
| ![tempo sync](assets/icons/src/tempo_sync.svg) | `tempo_sync` | `U+E0FB` | `BPM_SYNC`, `NOTE_SYNC` |

## Arrangement & Piano Roll

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![arpeggiator](assets/icons/src/arpeggiator.svg) | `arpeggiator` | `U+E06D` | `ARP` |
| ![arrangement](assets/icons/src/arrangement.svg) | `arrangement` | `U+E070` | `TRACKS_VIEW`, `MULTITRACK` |
| ![audio clip](assets/icons/src/audio_clip.svg) | `audio_clip` | `U+E071` | `AUDIO_REGION` |
| ![automation](assets/icons/src/automation.svg) | `automation` | `U+E06E` | `ENVELOPE_LANE` |
| ![automation read](assets/icons/src/automation_read.svg) | `automation_read` | `U+E17E` | `READ_AUTOMATION` |
| ![automation write](assets/icons/src/automation_write.svg) | `automation_write` | `U+E17F` | `WRITE_AUTOMATION` |
| ![chord](assets/icons/src/chord.svg) | `chord` | `U+E069` | `TRIAD` |
| ![dotted note](assets/icons/src/dotted_note.svg) | `dotted_note` | `U+E14F` | `DOTTED_GRID` |
| ![drum roll](assets/icons/src/drum_roll.svg) | `drum_roll` | `U+E152` | `FLAM`, `DRUMSTICKS` |
| ![flat](assets/icons/src/flat.svg) | `flat` | `U+E18B` | `ACCIDENTAL_FLAT` |
| ![ghost notes](assets/icons/src/ghost_notes.svg) | `ghost_notes` | `U+E150` | `GHOST_NOTE` |
| ![humanize](assets/icons/src/humanize.svg) | `humanize` | `U+E06C` | `GROOVE` |
| ![legato](assets/icons/src/legato.svg) | `legato` | `U+E0F4` | `SLUR` |
| ![micro timing](assets/icons/src/micro_timing.svg) | `micro_timing` | `U+E151` | `NUDGE_TIMING` |
| ![microtuning](assets/icons/src/microtuning.svg) | `microtuning` | `U+E166` | `SCALA_TUNING`, `TUNING_FORK` |
| ![midi clip](assets/icons/src/midi_clip.svg) | `midi_clip` | `U+E17D` | `MIDI_REGION` |
| ![natural](assets/icons/src/natural.svg) | `natural` | `U+E18C` | `ACCIDENTAL_NATURAL` |
| ![note](assets/icons/src/note.svg) | `note` | `U+E067` | `MUSIC_NOTE` |
| ![note double](assets/icons/src/note_double.svg) | `note_double` | `U+E068` | `BEAMED_NOTES` |
| ![note fx](assets/icons/src/note_fx.svg) | `note_fx` | `U+E125` | `MIDI_FX` |
| ![note history](assets/icons/src/note_history.svg) | `note_history` | `U+E195` | — |
| ![note list](assets/icons/src/note_list.svg) | `note_list` | `U+E194` | — |
| ![octave down](assets/icons/src/octave_down.svg) | `octave_down` | `U+E18E` | `OCTAVE_LOWER` |
| ![octave up](assets/icons/src/octave_up.svg) | `octave_up` | `U+E18D` | `OCTAVE_HIGHER` |
| ![pattern](assets/icons/src/pattern.svg) | `pattern` | `U+E123` | `MUSICAL_PATTERN` |
| ![pattern chain](assets/icons/src/pattern_chain.svg) | `pattern_chain` | `U+E124` | `SONG_CHAIN` |
| ![piano](assets/icons/src/piano.svg) | `piano` | `U+E064` | `KEYBOARD` |
| ![piano roll](assets/icons/src/piano_roll.svg) | `piano_roll` | `U+E065` | `MIDI_EDITOR` |
| ![quantize](assets/icons/src/quantize.svg) | `quantize` | `U+E06B` | `GRID_ALIGN` |
| ![ratchet](assets/icons/src/ratchet.svg) | `ratchet` | `U+E14B` | `STEP_RATCHET` |
| ![rest](assets/icons/src/rest.svg) | `rest` | `U+E14D` | `NOTE_REST`, `SILENCE_STEP` |
| ![root note](assets/icons/src/root_note.svg) | `root_note` | `U+E14A` | `BASE_KEY` |
| ![sample map](assets/icons/src/sample_map.svg) | `sample_map` | `U+E1A7` | — |
| ![scale snap](assets/icons/src/scale_snap.svg) | `scale_snap` | `U+E130` | `SCALE_LOCK`, `KEY_SCALE` |
| ![sharp](assets/icons/src/sharp.svg) | `sharp` | `U+E18A` | `ACCIDENTAL_SHARP` |
| ![step sequencer](assets/icons/src/step_sequencer.svg) | `step_sequencer` | `U+E066` | `PAD_GRID` |
| ![swing](assets/icons/src/swing.svg) | `swing` | `U+E12E` | `SHUFFLE_GROOVE` |
| ![tie](assets/icons/src/tie.svg) | `tie` | `U+E14C` | `NOTE_TIE` |
| ![time signature](assets/icons/src/time_signature.svg) | `time_signature` | `U+E18F` | `METER_SIGNATURE` |
| ![timeline marker](assets/icons/src/timeline_marker.svg) | `timeline_marker` | `U+E06F` | `SECTION_MARKER` |
| ![track add](assets/icons/src/track_add.svg) | `track_add` | `U+E17B` | `ADD_TRACK` |
| ![track remove](assets/icons/src/track_remove.svg) | `track_remove` | `U+E17C` | `REMOVE_TRACK` |
| ![tracker](assets/icons/src/tracker.svg) | `tracker` | `U+E122` | `TRACKER_VIEW` |
| ![triplet](assets/icons/src/triplet.svg) | `triplet` | `U+E14E` | `TRIPLET_GRID` |
| ![velocity](assets/icons/src/velocity.svg) | `velocity` | `U+E06A` | `NOTE_VELOCITY` |

## DAW Editing Tools

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![crossfade](assets/icons/src/crossfade.svg) | `crossfade` | `U+E104` | `XFADE` |
| ![fade in](assets/icons/src/fade_in.svg) | `fade_in` | `U+E102` | `CLIP_FADE_IN` |
| ![fade out](assets/icons/src/fade_out.svg) | `fade_out` | `U+E103` | `CLIP_FADE_OUT` |
| ![magnet](assets/icons/src/magnet.svg) | `magnet` | `U+E07B` | `SNAP` |
| ![normalize](assets/icons/src/normalize.svg) | `normalize` | `U+E107` | `NORMALIZE_AUDIO` |
| ![reverse audio](assets/icons/src/reverse_audio.svg) | `reverse_audio` | `U+E105` | `REVERSE`, `REVERSE_CLIP` |
| ![sample trim](assets/icons/src/sample_trim.svg) | `sample_trim` | `U+E149` | `TRIM_CLIP` |
| ![slice](assets/icons/src/slice.svg) | `slice` | `U+E144` | `SLICE_AUDIO` |
| ![slice marker](assets/icons/src/slice_marker.svg) | `slice_marker` | `U+E145` | `TRANSIENT_MARKER` |
| ![time stretch](assets/icons/src/time_stretch.svg) | `time_stretch` | `U+E106` | `WARP`, `STRETCH` |
| ![tool eraser](assets/icons/src/tool_eraser.svg) | `tool_eraser` | `U+E075` | `ERASER` |
| ![tool glue](assets/icons/src/tool_glue.svg) | `tool_glue` | `U+E077` | `GLUE_TOOL` |
| ![tool hand](assets/icons/src/tool_hand.svg) | `tool_hand` | `U+E07A` | `PAN_TOOL` |
| ![tool mute](assets/icons/src/tool_mute.svg) | `tool_mute` | `U+E078` | `MUTE_TOOL` |
| ![tool pencil](assets/icons/src/tool_pencil.svg) | `tool_pencil` | `U+E073` | `DRAW_TOOL` |
| ![tool pointer](assets/icons/src/tool_pointer.svg) | `tool_pointer` | `U+E072` | `SELECT_TOOL` |
| ![tool razor](assets/icons/src/tool_razor.svg) | `tool_razor` | `U+E074` | `SPLIT_TOOL`, `RAZOR` |
| ![tool slip](assets/icons/src/tool_slip.svg) | `tool_slip` | `U+E076` | `SLIP_TOOL` |
| ![tool zoom](assets/icons/src/tool_zoom.svg) | `tool_zoom` | `U+E079` | `ZOOM_TOOL` |
| ![zero crossing](assets/icons/src/zero_crossing.svg) | `zero_crossing` | `U+E146` | `ZERO_SNAP` |

## Meters & Visualizers

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![analysis overview](assets/icons/src/analysis_overview.svg) | `analysis_overview` | `U+E1A4` | — |
| ![audio analyze](assets/icons/src/audio_analyze.svg) | `audio_analyze` | `U+E0C0` | `ANALYZE_AUDIO` |
| ![audio capture](assets/icons/src/audio_capture.svg) | `audio_capture` | `U+E1A6` | — |
| ![beat detector](assets/icons/src/beat_detector.svg) | `beat_detector` | `U+E115` | `ONSET_DETECTOR` |
| ![clipping](assets/icons/src/clipping.svg) | `clipping` | `U+E156` | `OVERLOAD`, `PEAK_CLIP` |
| ![correlation](assets/icons/src/correlation.svg) | `correlation` | `U+E15D` | `PHASE_CORRELATION` |
| ![dc offset](assets/icons/src/dc_offset.svg) | `dc_offset` | `U+E15F` | `DC_BIAS` |
| ![goniometer](assets/icons/src/goniometer.svg) | `goniometer` | `U+E07F` | `VECTORSCOPE`, `STEREO_FIELD` |
| ![latency](assets/icons/src/latency.svg) | `latency` | `U+E16F` | `AUDIO_LATENCY` |
| ![level meter](assets/icons/src/level_meter.svg) | `level_meter` | `U+E07D` | `BAR_CHART_2`, `PEAK_METER` |
| ![lufs](assets/icons/src/lufs.svg) | `lufs` | `U+E15B` | `LOUDNESS` |
| ![oscilloscope](assets/icons/src/oscilloscope.svg) | `oscilloscope` | `U+E07C` | `PULSE_LINE` |
| ![phase scope](assets/icons/src/phase_scope.svg) | `phase_scope` | `U+E15E` | `LISSAJOUS` |
| ![pitch tracker](assets/icons/src/pitch_tracker.svg) | `pitch_tracker` | `U+E110` | `PITCH_FOLLOWER` |
| ![sample rate](assets/icons/src/sample_rate.svg) | `sample_rate` | `U+E173` | `SAMPLING_RATE`, `KHZ` |
| ![signal monitor](assets/icons/src/signal_monitor.svg) | `signal_monitor` | `U+E080` | `SEARCH_PROBE` |
| ![spectrogram](assets/icons/src/spectrogram.svg) | `spectrogram` | `U+E15A` | `WATERFALL` |
| ![spectrum analyzer](assets/icons/src/spectrum_analyzer.svg) | `spectrum_analyzer` | `U+E07E` | `SPECTRUM`, `FFT` |
| ![true peak](assets/icons/src/true_peak.svg) | `true_peak` | `U+E15C` | `INTERSAMPLE_PEAK` |
| ![tuner](assets/icons/src/tuner.svg) | `tuner` | `U+E081` | `PITCH_TUNER` |
| ![waveform time](assets/icons/src/waveform_time.svg) | `waveform_time` | `U+E1A5` | — |

## Application & GUI

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![ab compare](assets/icons/src/ab_compare.svg) | `ab_compare` | `U+E10A` | `COMPARE` |
| ![add](assets/icons/src/add.svg) | `add` | `U+E082` | `PLUS` |
| ![alert](assets/icons/src/alert.svg) | `alert` | `U+E093` | `ALERT_OCTAGON` |
| ![auto arrange](assets/icons/src/auto_arrange.svg) | `auto_arrange` | `U+E1A1` | — |
| ![auto open](assets/icons/src/auto_open.svg) | `auto_open` | `U+E197` | — |
| ![buffer size](assets/icons/src/buffer_size.svg) | `buffer_size` | `U+E170` | `AUDIO_BUFFER` |
| ![clipboard](assets/icons/src/clipboard.svg) | `clipboard` | `U+E088` | `PASTE` |
| ![close](assets/icons/src/close.svg) | `close` | `U+E083` | `CROSS`, `CANCEL` |
| ![code](assets/icons/src/code.svg) | `code` | `U+E097` | `SCRIPT` |
| ![cpu](assets/icons/src/cpu.svg) | `cpu` | `U+E091` | `DSP_LOAD` |
| ![delete bin](assets/icons/src/delete_bin.svg) | `delete_bin` | `U+E084` | `TRASH` |
| ![density comfortable](assets/icons/src/density_comfortable.svg) | `density_comfortable` | `U+E19D` | — |
| ![density compact](assets/icons/src/density_compact.svg) | `density_compact` | `U+E19B` | — |
| ![density standard](assets/icons/src/density_standard.svg) | `density_standard` | `U+E19C` | — |
| ![detach panel](assets/icons/src/detach_panel.svg) | `detach_panel` | `U+E1A9` | — |
| ![dock panel](assets/icons/src/dock_panel.svg) | `dock_panel` | `U+E1AA` | — |
| ![download](assets/icons/src/download.svg) | `download` | `U+E0DC` | — |
| ![edit](assets/icons/src/edit.svg) | `edit` | `U+E085` | `PENCIL` |
| ![error warning](assets/icons/src/error_warning.svg) | `error_warning` | `U+E092` | `WARNING` |
| ![export](assets/icons/src/export.svg) | `export` | `U+E08D` | `BOUNCE`, `SHARE` |
| ![external link](assets/icons/src/external_link.svg) | `external_link` | `U+E0BC` | — |
| ![eye](assets/icons/src/eye.svg) | `eye` | `U+E09E` | `VISIBLE` |
| ![eye off](assets/icons/src/eye_off.svg) | `eye_off` | `U+E09F` | `HIDDEN` |
| ![file](assets/icons/src/file.svg) | `file` | `U+E193` | — |
| ![file copy](assets/icons/src/file_copy.svg) | `file_copy` | `U+E086` | `DUPLICATE` |
| ![folder add](assets/icons/src/folder_add.svg) | `folder_add` | `U+E089` | `NEW_FOLDER` |
| ![folder open](assets/icons/src/folder_open.svg) | `folder_open` | `U+E08A` | `DIRECTORY` |
| ![follow selection](assets/icons/src/follow_selection.svg) | `follow_selection` | `U+E196` | — |
| ![fullscreen](assets/icons/src/fullscreen.svg) | `fullscreen` | `U+E09B` | `MAXIMIZE` |
| ![fullscreen exit](assets/icons/src/fullscreen_exit.svg) | `fullscreen_exit` | `U+E0EC` | `MINIMIZE`, `EXIT_FULLSCREEN` |
| ![history](assets/icons/src/history.svg) | `history` | `U+E0C1` | `RECENT` |
| ![home](assets/icons/src/home.svg) | `home` | `U+E0C2` | — |
| ![information](assets/icons/src/information.svg) | `information` | `U+E094` | `INFO` |
| ![inspector](assets/icons/src/inspector.svg) | `inspector` | `U+E1A8` | — |
| ![layout grid](assets/icons/src/layout_grid.svg) | `layout_grid` | `U+E09A` | `MODULE_RACK` |
| ![link](assets/icons/src/link.svg) | `link` | `U+E0A0` | `CHAIN_LINK` |
| ![lock](assets/icons/src/lock.svg) | `lock` | `U+E09C` | `LOCKED` |
| ![match case](assets/icons/src/match_case.svg) | `match_case` | `U+E190` | `FONT_FAMILY` |
| ![mind map](assets/icons/src/mind_map.svg) | `mind_map` | `U+E098` | `NODE_GRAPH` |
| ![missing sample](assets/icons/src/missing_sample.svg) | `missing_sample` | `U+E16E` | `OFFLINE_SAMPLE` |
| ![more](assets/icons/src/more.svg) | `more` | `U+E0A3` | `MORE_VERT` |
| ![more horizontal](assets/icons/src/more_horizontal.svg) | `more_horizontal` | `U+E0F1` | `MORE_HORIZ`, `ELLIPSIS` |
| ![move panel](assets/icons/src/move_panel.svg) | `move_panel` | `U+E1AC` | — |
| ![overlay panel](assets/icons/src/overlay_panel.svg) | `overlay_panel` | `U+E1AD` | — |
| ![oversampling](assets/icons/src/oversampling.svg) | `oversampling` | `U+E172` | `UPSAMPLE` |
| ![palette](assets/icons/src/palette.svg) | `palette` | `U+E099` | `COLOR_PICKER` |
| ![panel bottom](assets/icons/src/panel_bottom.svg) | `panel_bottom` | `U+E10D` | `DOCK_BOTTOM` |
| ![panel top](assets/icons/src/panel_top.svg) | `panel_top` | `U+E1AB` | `DOCK_TOP` |
| ![patch new](assets/icons/src/patch_new.svg) | `patch_new` | `U+E0BE` | `NEW_PATCH` |
| ![patch presets](assets/icons/src/patch_presets.svg) | `patch_presets` | `U+E0BF` | `PRESET_BROWSER` |
| ![pin](assets/icons/src/pin.svg) | `pin` | `U+E0C3` | — |
| ![pin active](assets/icons/src/pin_active.svg) | `pin_active` | `U+E0C4` | — |
| ![power](assets/icons/src/power.svg) | `power` | `U+E0C9` | — |
| ![preset next](assets/icons/src/preset_next.svg) | `preset_next` | `U+E16B` | `NEXT_PRESET` |
| ![preset previous](assets/icons/src/preset_previous.svg) | `preset_previous` | `U+E16A` | `PREV_PRESET` |
| ![project](assets/icons/src/project.svg) | `project` | `U+E08C` | `DAW_PROJECT` |
| ![project new](assets/icons/src/project_new.svg) | `project_new` | `U+E0BD` | `NEW_PROJECT` |
| ![question](assets/icons/src/question.svg) | `question` | `U+E095` | `HELP` |
| ![redo](assets/icons/src/redo.svg) | `redo` | `U+E08F` | `HISTORY_FORWARD` |
| ![refresh](assets/icons/src/refresh.svg) | `refresh` | `U+E0C6` | `RELOAD` |
| ![render note](assets/icons/src/render_note.svg) | `render_note` | `U+E1A2` | — |
| ![reset default](assets/icons/src/reset_default.svg) | `reset_default` | `U+E16D` | `INIT_PATCH`, `DEFAULT_VALUE` |
| ![revert](assets/icons/src/revert.svg) | `revert` | `U+E168` | `REVERT_FILE` |
| ![sample import](assets/icons/src/sample_import.svg) | `sample_import` | `U+E0E2` | — |
| ![save](assets/icons/src/save.svg) | `save` | `U+E08B` | `FLOPPY` |
| ![save as](assets/icons/src/save_as.svg) | `save_as` | `U+E167` | — |
| ![scissors cut](assets/icons/src/scissors_cut.svg) | `scissors_cut` | `U+E087` | `CUT` |
| ![search](assets/icons/src/search.svg) | `search` | `U+E0A2` | `FIND` |
| ![settings](assets/icons/src/settings.svg) | `settings` | `U+E090` | `PREFERENCES`, `CONFIG` |
| ![sidebar left](assets/icons/src/sidebar_left.svg) | `sidebar_left` | `U+E10B` | `PANEL_LEFT` |
| ![sidebar right](assets/icons/src/sidebar_right.svg) | `sidebar_right` | `U+E10C` | `PANEL_RIGHT` |
| ![snapshot](assets/icons/src/snapshot.svg) | `snapshot` | `U+E169` | `STATE_SNAPSHOT`, `CAMERA` |
| ![star](assets/icons/src/star.svg) | `star` | `U+E108` | `FAVORITE` |
| ![star active](assets/icons/src/star_active.svg) | `star_active` | `U+E109` | `FAVORITE_ACTIVE` |
| ![terminal box](assets/icons/src/terminal_box.svg) | `terminal_box` | `U+E096` | `CONSOLE_BOX` |
| ![theme dark](assets/icons/src/theme_dark.svg) | `theme_dark` | `U+E19A` | — |
| ![theme light](assets/icons/src/theme_light.svg) | `theme_light` | `U+E199` | — |
| ![timer](assets/icons/src/timer.svg) | `timer` | `U+E192` | — |
| ![undo](assets/icons/src/undo.svg) | `undo` | `U+E08E` | `HISTORY_BACK` |
| ![unlink](assets/icons/src/unlink.svg) | `unlink` | `U+E0A1` | `BROKEN_LINK` |
| ![unlock](assets/icons/src/unlock.svg) | `unlock` | `U+E09D` | `UNLOCKED` |
| ![unpin](assets/icons/src/unpin.svg) | `unpin` | `U+E0C5` | — |
| ![upload](assets/icons/src/upload.svg) | `upload` | `U+E0DD` | — |
| ![whole word](assets/icons/src/whole_word.svg) | `whole_word` | `U+E191` | — |
| ![xrun](assets/icons/src/xrun.svg) | `xrun` | `U+E171` | `BUFFER_UNDERRUN`, `DROPOUT` |
| ![zoom actual size](assets/icons/src/zoom_actual_size.svg) | `zoom_actual_size` | `U+E198` | — |
| ![zoom in](assets/icons/src/zoom_in.svg) | `zoom_in` | `U+E0D1` | — |
| ![zoom out](assets/icons/src/zoom_out.svg) | `zoom_out` | `U+E0D2` | — |

## Navigation & Checkboxes

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![arrow down](assets/icons/src/arrow_down.svg) | `arrow_down` | `U+E0A5` | `DOWN` |
| ![arrow left](assets/icons/src/arrow_left.svg) | `arrow_left` | `U+E0A6` | `LEFT` |
| ![arrow left right](assets/icons/src/arrow_left_right.svg) | `arrow_left_right` | `U+E0A8` | `HORIZONTAL_ARROWS` |
| ![arrow right](assets/icons/src/arrow_right.svg) | `arrow_right` | `U+E0A7` | `RIGHT` |
| ![arrow up](assets/icons/src/arrow_up.svg) | `arrow_up` | `U+E0A4` | `UP` |
| ![arrow up down](assets/icons/src/arrow_up_down.svg) | `arrow_up_down` | `U+E0A9` | `VERTICAL_ARROWS` |
| ![caret down](assets/icons/src/caret_down.svg) | `caret_down` | `U+E0DE` | — |
| ![caret left](assets/icons/src/caret_left.svg) | `caret_left` | `U+E0EE` | — |
| ![caret right](assets/icons/src/caret_right.svg) | `caret_right` | `U+E0EF` | — |
| ![caret up](assets/icons/src/caret_up.svg) | `caret_up` | `U+E0ED` | — |
| ![check](assets/icons/src/check.svg) | `check` | `U+E0F0` | `CHECKMARK`, `OK` |
| ![check circle](assets/icons/src/check_circle.svg) | `check_circle` | `U+E0DB` | `SUCCESS` |
| ![checkbox blank](assets/icons/src/checkbox_blank.svg) | `checkbox_blank` | `U+E0AE` | `CHECKBOX_UNCHECKED` |
| ![checkbox blank circle](assets/icons/src/checkbox_blank_circle.svg) | `checkbox_blank_circle` | `U+E0B0` | `RADIO_BLANK` |
| ![checkbox checked](assets/icons/src/checkbox_checked.svg) | `checkbox_checked` | `U+E0AF` | `CHECKED` |
| ![checkbox checked circle](assets/icons/src/checkbox_checked_circle.svg) | `checkbox_checked_circle` | `U+E0B1` | `RADIO_CHECKED` |
| ![checkbox multiple](assets/icons/src/checkbox_multiple.svg) | `checkbox_multiple` | `U+E0B2` | `MULTI_SELECT` |
| ![chevron down](assets/icons/src/chevron_down.svg) | `chevron_down` | `U+E0AB` | `CHEV_DOWN` |
| ![chevron left](assets/icons/src/chevron_left.svg) | `chevron_left` | `U+E0AC` | `CHEV_LEFT` |
| ![chevron right](assets/icons/src/chevron_right.svg) | `chevron_right` | `U+E0AD` | `CHEV_RIGHT` |
| ![chevron up](assets/icons/src/chevron_up.svg) | `chevron_up` | `U+E0AA` | `CHEV_UP` |
| ![close circle](assets/icons/src/close_circle.svg) | `close_circle` | `U+E0B9` | — |
| ![dot](assets/icons/src/dot.svg) | `dot` | `U+E0E6` | — |
| ![drag handle](assets/icons/src/drag_handle.svg) | `drag_handle` | `U+E0B3` | `REORDER`, `GRIP` |
| ![subtract](assets/icons/src/subtract.svg) | `subtract` | `U+E0D0` | `MINUS` |

## Brand marks

| Icon | Name | Codepoint | Aliases |
|:---:|---|---|---|
| ![amiga](assets/icons/src/amiga.svg) | `amiga` | `U+E176` | `AMIGA_CHECK`, `AMIGA_V` |
| ![commodore](assets/icons/src/commodore.svg) | `commodore` | `U+E175` | `C64`, `CHICKEN_LIPS` |

<!-- end icons -->

## Use the font

Copy [pertylizer-font.ttf](assets/fonts/pertylizer-font.ttf) next to your stylesheet.
Each icon has a stable codepoint in the Unicode Private Use Area. Apply the font to
the icon itself, since other fonts may assign different symbols to these characters.
The font includes [two brand marks with separate terms](#license).

```css
@font-face {
  font-family: "Pertylizer Font";
  src: url("./pertylizer-font.ttf") format("truetype");
}

.audio-icon {
  font: 24px/1 "Pertylizer Font";
}
```

```html
<button type="button" aria-label="Play">
  <span class="audio-icon" aria-hidden="true">&#xE056;</span>
</button>
```

For a single icon, copy the path from [play.svg](assets/icons/src/play.svg) into an
inline SVG. Keep the accessible name on the button and hide the decorative graphic
from assistive technology. The path inherits the button’s text color.

```html
<button type="button" aria-label="Play">
  <svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24">
    <path fill="currentColor" d="M7 3.5 21.5 12 7 20.5V3.5Z"/>
  </svg>
</button>
```

## Build and test

The distributed files are ready to use. To contribute, install Python 3.10 or
later (CI uses 3.12), Cairo development headers and pkg-config. On Debian or
Ubuntu, install `python3-venv python3-dev libcairo2-dev pkg-config build-essential`.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements-dev.txt
```

Edit [icon_definitions.py](scripts/icon_definitions.py). Preserve existing names,
aliases and codepoints. Names and aliases must be unambiguous regardless of case.

- For a new icon, choose an unused codepoint from `U+E000`–`U+F8FF`.
  Use four uppercase hex digits without the `U+` prefix in
  [codepoints.json](assets/icons/codepoints.json), for example `"new_icon": "E1AE"`.
- Append a matching line to [icon-compatibility.txt](scripts/icon-compatibility.txt)
  with space-separated fields, for example `E1AE new_icon EXAMPLE_ALIAS`.
  When adding an alias to an existing icon, append it to the corresponding line too.
- Run `python scripts/build_font.py` after editing. It regenerates the TTF, SVGs,
  catalogue, banner, icon count and README tables. Edit the generator for table layout changes.

Run the same checks as CI from the repository root. The `--check` option compares
a clean rebuild with the checked-in files without overwriting them.

```sh
ruff check scripts
ruff format --check scripts
python scripts/build_font.py --check
python scripts/verify_font.py
python scripts/test_geometry.py
python scripts/package_release.py
```

Inspect similar pairs reported by `verify_font.py` at 16 and 24 px.
Check the [catalogue](catalogue.html) at 16, 20, 24 and 32 px in both themes.
See the [icon design guidelines](docs/icon-design-rules.md) for details.

## Publishing

After the checks pass on `main`, GitHub Actions deploys the [catalogue](https://pertyjons.github.io/pertylizer-font/).
To release a new font, increase [VERSION](VERSION) (format `X.YYY`), rebuild the assets
and commit the changes together. Once the push to `main` passes verification, GitHub
Actions creates an annotated tag such as `v1.408` on the verified commit and publishes
the TTF, SVG archive, offline catalogue, codepoint map and license files.

Pushes with an unchanged version skip publication. If publication fails, rerun the
failed job. It can reuse a tag on the same commit and refuses to move an existing tag.
Manually pushed `v` tags must match the tagged commit’s `VERSION`.

## License

Original project code and artwork are available under [MIT](LICENSE-MIT) or
[Apache-2.0](LICENSE-APACHE), at your option. These licenses exclude the two
brand marks included in the font and SVG collection.

- **Commodore** (`U+E175`) is an adaptation distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- **Amiga** (`U+E176`) depicts the Amiga checkmark. The project claims no rights to the underlying logo.

The project grants no trademark rights. See [NOTICE.md](NOTICE.md) for credits and sources.
