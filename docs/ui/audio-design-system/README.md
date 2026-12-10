# Audio UI System

Version 0.1 · independent design proposal · 2026-12-10

A reusable, brand-neutral component system for musical software: desktop plug-ins, touch applications and compact hardware displays. This is a new implementation, not a reconstruction of any single product.

[Interactive specimen (HTML)](index.html) · [Design tokens](tokens.json)

## Principles

- Instrument, not ornament: every mark has a documented semantic role.
- Primary state surface + compact inspector + transport/status.
- Neutral surfaces; one accent for active manipulation. Warning and clipping are separate semantic roles.
- Tabular parameter values, explicit units and persistent labels.
- Separate current, planned, selected, disabled and modulated state; use shape or stroke in addition to colour.
- Direct manipulation must have keyboard/encoder equivalents, undo and reset.
- Audio processing is independent of UI rendering; real-time audio code is outside this kit.

## Foundations

The token values are proposed defaults, not measured values from an external product. CSS pixels are logical units, not physical hardware pixels.

| Group | Definition |
|---|---|
| Grid | 4 px base; 8/12/16/24/32 px spacing |
| Typography | system sans for labels, system monospace with tabular numbers for values |
| Density | compact 24 px control row; regular 32 px; touch target 44 px minimum |
| Geometry | 1 px strokes, 2/4 px radii; no decorative shadows |
| Themes | light and dark semantic palettes |
| State | idle, hover, focus, selected, active, disabled, modulated, warning |
| Motion | 120 ms interface transition; reduce motion preference respected |

## Component inventory

| Component | Semantic contract | Input |
|---|---|---|
| Parameter slider | bounded value, unit, default, modulation range | drag, arrows, encoder, reset |
| Numeric field | explicit value and precision, clamp on commit | text, arrows, encoder |
| Bipolar slider | zero midpoint; signed quantity | drag, arrows, reset |
| Rotary control | angular position represents normalized value | vertical drag or keyboard/encoder |
| Toggle / segment | persistent binary or exclusive state | click, key, encoder selection |
| Momentary pad | active while held; release/cancel clears | press/release, key down/up |
| Step grid | enabled steps, current step and selection are distinct | toggle, directional navigation |
| XY control | two separately labeled parameters | drag or independent axes |
| Envelope | time and normalized amplitude, ordered breakpoints | select/edit points; numeric alternative |
| Waveform | sample/time domain; selection is not playhead | selection handles, scrub |
| Routing graph | directed edges, selected node, explicit route status | select node; editing via inspector |
| Slice map | source order vs playback order | reorder, keyboard move |
| Meter | calibrated level, peak and clipping | read-only; peak reset |
| Inspector | selected object and editable parameters | standard controls |
| Transport | run/stop, tempo, position, clock source | explicit actions |

## Composition rules

Desktop: state surface occupies the largest region; inspector stays adjacent. Avoid duplicate controls in the plot and inspector unless they share state. Touch: expose one selected layer at a time; all primary gestures have visible alternatives. Embedded: use focus rings, label/value pairs, deterministic encoder assignments, and no hover-only functions. For monochrome displays, preserve fill/outline/pattern distinctions.

## Acceptance checks

- Keyboard operation, focus visibility and no pointer-only essential action.
- Values remain legible at 100% and 200% zoom; labels and units do not disappear.
- Same parameter ID and units across all views; normalized mapping separate from display formatting.
- Randomized processes expose seed; destructive edits require recovery.
- Render budget and actual device contrast require product-level validation.

## Scope / provenance

The original component code, palette, names and specimens are newly authored for this kit. No third-party product screenshots, fonts, SVG, source code, audio or presets are included. General interaction concepts are informed by the existing [musical-state visualization research](../frond-grid-state-visualization.md) and [canonical reference card](../../../sources/ui/frond-grid.md). Keep source attribution in research, not in component names. The HTML is a visual interaction prototype with synthetic data, not a DSP implementation or an audited accessibility library. No licence is assigned to this new work here; repository owner decides distribution terms.
