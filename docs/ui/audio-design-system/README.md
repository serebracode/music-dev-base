# Audio interface visual-language atlas

Version 0.2 · visual research and independent reconstruction · 2026-12-13

This is not a generic UI kit. It is a portable atlas of **three observed families of musical-interface graphics**: diagrammatic score, instrument field, and technical signal display. The families were derived from a direct visual review of the public Frond Grid catalogue and product screens, then reconstructed with original geometry, synthetic data and neutral terminology.

[Open the interactive atlas](index.html) · [Preview](preview.svg) · [Tokens](tokens/tokens.json) · [Research](research/visual-audit.md)

## How to use it

1. Pick the primary musical state first: path, event, material, topology, trajectory, or signal.
2. Pick a family because that state needs it — not because the interface wants a fashionable dark background.
3. Compose a state surface, a nearby inspector and a compact transport/status strip.
4. Reuse SVG primitives and token groups; do not merge families into a fictional house style.

## Atlas

| Family | Good at | Primary marks | Components |
| --- | --- | --- | --- |
| **Score field** | editable timing, voice movement, source/destination | thin rules, lanes, bars, trajectories | [trajectory](components/visualization/trajectory.svg), [event grid](components/sequencers/event-grid.svg), [mapping](components/routing/source-destination.svg) |
| **Instrument field** | a physical or gestural process that is itself playable | sparse points, orbits, cells, force lines | [orbit surface](components/visualization/orbit-surface.svg), [node field](components/routing/node-field.svg) |
| **Technical display** | dense parameter control and diagnostics | small type, rulers, traces, compact panels | [meter/ruler](components/displays/meter-ruler.svg), [value strip](components/controls/value-strip.svg) |

The first two require direct manipulation. The third is intentionally more compact; it must never pretend to be a toy piano with a spectrum pasted on top.

## Evidence and boundaries

Observed values are marked `observed`; screen-derived proportions without a calibration target are `estimated`; all reusable values are `reconstructed`. No screen captures, proprietary fonts, names, preset data, code or graphic assets are included. The source is retained in [sources](research/sources.md); the canonical repository card remains [Frond Grid](../../../sources/ui/frond-grid.md), reuse `D`.

## Portability

SVG files describe geometry, CSS custom properties expose visual roles, and JSON provides implementation-neutral tokens. For JUCE/iPlug2/Canvas/SDL: map a token role to a paint primitive, retain the semantic IDs in component metadata, and render the same state model. For Figma: import SVGs as construction diagrams, not final branded assets.

## Verification

The HTML specimen contains generated data only. It was checked at desktop and narrow-width layouts; controls expose a visible alternate to pointer dragging. The SVGs are original and do not reconstruct a whole Frond Grid interface.
