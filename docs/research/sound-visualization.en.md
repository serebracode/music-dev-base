# Sound visualization: measurement, semantics and state

[RU](sound-visualization.md) | [EN](sound-visualization.en.md)

Reference case: [Rhythmer OS](../../sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md), reviewed 2026-11-19.

Four distinct layers must not be confused:

- signal displays: waveform, spectrum and spectrogram;
- derived descriptors: centroid, attack, roughness, loudness and diagnostics;
- state/performance displays: notes, meters, pitch, pan and parameters;
- semantic/symbolic graphics: engine identity, category and metaphor.

Rhythmer OS deliberately uses the last two. Twenty engine-specific geometric sculptures respond to track meter, held notes, pitch, pan, preset identity and selected kit pad. Upstream explicitly says they are not measured spectra, sampled waveforms or per-pad meters.

The renderer also provides a useful embedded budget: native JUCE drawing at 320×240, 20 Hz visual phase, at most 384 depth-sorted faces and 16 bounded gesture records, with no audio-thread taps, locks or allocations.

For DigiTool, treat visual grammar as an output after synthesis, measured features, perception and language—not as a substitute for them. Record which inputs are measured versus state/metadata; version the mapping; validate recognition and false interpretation; keep sound QA separate from visual QA; and avoid assigning words such as “bright” or “warm” to shapes without a user study.

[Rhythmer OS](../devices/mpc-sample/README.en.md) · [research foundations](README.en.md) · [firmware UI](../ui/firmware-patterns.md)

## Performance replay: 404tui

[404tui](../devices/sp-404mkii/404tui.md) joins audio with pad hits, controllers, clock and observable status:

`audio + performance events + observable device state → explainable replay`

This is neither spectrum nor semantic sculpture. Its strength is action-to-sound causality; its limit is observability. Missing events must not be invented. QA covers alignment, missing events, drift, latency and firmware/transport provenance.

## Digitone II parameter displays

The [display-grammar note and atlas plan (RU)](../devices/digitone-ii/display-grammar.md) separates the source's stock-widget classification from custom Waverider overlays. A parameter glyph is not a measured timbre. Next: DN2-DISPLAY-001, six display examples under fixed conditions, followed by an Original/Variant usability check. The atlas has not been collected; shape-to-semantics mappings remain unvalidated.
