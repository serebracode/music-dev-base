# Frond Grid: working patterns for musical-state visualization

Source: [official Frond Grid site](https://frondgrid.com/). Reviewed 2026-11-21 from public product pages and the EULA. This analyses observed interface techniques; no code, artwork, or assets are extracted.

## Core principle

A visual object should simultaneously be the model of a process, its current state, and a direct way to change that state. If a graphic cannot answer at least one of “what is happening?”, “what changes now?”, or “where can I intervene?”, do not add it as a decorative visualizer.

## Applicable representations

| Job | Observed pattern | Minimum semantics for an independent implementation |
| --- | --- | --- |
| Generative sequencer / routing | **Network map** in RELAY: nodes are voices/drums, links are next-event routes, link ticks are delay, node arcs are charge/trigger | node type, direction, time-to-next event, active/disabled state, selected node; drag changes topology rather than just position |
| Voice leading / automation | **Editable trajectories** in FLOW: lines are individual voices across chords; points can be dragged or added | x = musical time/transition, y = pitch/parameter, stable voice ID, shared notes remain stationary; undo/redo and A/B comparison are required |
| Gesture control | **2D orbit** in WEFT: a grabbed line has horizontal/vertical dimensions | label axes or explain them in focused help; make spring-back/hold explicit; provide a keyboard/touch path |
| Slice rearrangement | **Source → destination mapping** in CUT: waveform and lines show where every slice now plays | original order, result order, active slice and grid/bar scope; show seed if randomisation is reproducible |
| Timbre selection | **Timbre map** in MOSAIC: roles are ordered by brightness and point selection chooses a sound | documented coordinates/descriptors, current role, source/selected candidate and distance/variation; never pass an unlabelled cloud off as analysis |
| Event density / stochastic layer | **Planned vs played marks** in FIELD: played boxes, queued hollow boxes, grid/ring/spatial views share events | event ID, scheduled/played/cancelled state, time, source and chance; views read shared state, not randomise independently |
| Physical or rule system | **Simulation as instrument** in BUBBLE STUDIO and COLONY: bubbles/cells are directly touched and their dynamics make sound | object-property-to-sound mapping, reset/seed/freeze, CPU/voice limit, and live-vs-recorded distinction |
| Technical DSP explanation | **Linked diagnostics** in ODD PARTS: SAND, FLOW, V×I and SPECTRUM coexist with selected circuit part | one selected entity shared across views; named axes/units where applicable; diagnostic visual does not prove sound quality |

## Desktop plug-in contract

RELAY gives a concrete hierarchy: a main state surface dominates; a compact inspector exposes selected values; a small operation/rule strip stays close to the surface; transport/performance state stays visible. Reuse the hierarchy, not the appearance.

Before implementation, an agent must state:

- **Primary surface** — graph, curve, event timeline, grid, or map.
- **State legend** — what shape, position, edge, opacity, colour or motion encodes; do not overload a channel with unrelated meanings.
- **Inspector** — selected-object parameters and units, without duplicating every global control.
- **Temporal truth** — current playhead/event versus future plan versus persisted result.
- **Recovery** — seed, undo/redo, snapshots and reset semantics, especially for chance and simulation.
- **Performance budget** — render-rate updates stay separate from the audio thread; simplify/cap visuals before they threaten audio.

## Mobile and firmware

Do not transplant the desktop canvas. Retain one semantic surface, but show only selection, critical status and one detail layer at once. A node graph becomes a focusable list/mini-map; curves become one selected lane; dense diagnostics become switchable modes. In firmware, selected parameter, value, modulation source and playback state must remain legible without pointer hover.

## Licence boundary

Frond Grid is a commercial reference with reuse `D`. Its EULA prohibits reverse engineering/modification and redistribution of software/assets. An agent may use only abstract design requirements; implementations must use independent visuals and separately licensed UI/DSP libraries.
