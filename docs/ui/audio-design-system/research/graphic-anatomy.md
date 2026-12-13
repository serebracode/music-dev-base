# Graphic anatomy

## Composition

The recurring plug-in composition is `state surface → local operations → compact parameters → transport/status`. The primary surface typically consumes 55–75% of the visible visual weight. Its relationship with the inspector is adjacent rather than modal: selection in a graph, curve or map owns the values nearby. Negative space is functional — it separates trajectories, nodes and diagnostics so that motion remains readable.

## Type and geometry

Observed screens use compact sans labels, narrow technical captions and tabular-feeling numeric columns. Exact typeface and font metrics are not asserted here. Values are commonly aligned to an edge, with unit and label subordinate. Lines read around 1 px at screen scale; radii range from square to modest, rather than a blanket rounded-card grammar. Marks are elementary: circular nodes, rectangular events, hairline grids, dots, ticked connections and unfilled future states.

## Colour and contrast

Colour is structural, not decorative: neutral grounds carry the diagram; a saturated signal colour identifies active state or a data family; warnings are distinct. There is no stable global Frond palette. The reconstructed palettes in `tokens/` retain contrast roles but do not reproduce product palettes. Opacity is useful for planned, historical, disabled and field-density layers; it must not be the only distinction for an essential state.

## Dynamic states

| State | Recommended graphic behaviour |
| --- | --- |
| default | neutral line or fill; label remains legible |
| hover/focus | outline + explicit focus ring, no required hover-only information |
| selected | fill inversion or heavier stroke; inspector title updates |
| active/playback | position, pulse or sweep tied to time |
| modulated | secondary ghost trajectory, bracket or source label |
| planned | outline/dash or low-opacity future token |
| disabled | reduced contrast plus unavailable semantics |
| transition | interpolate only state movement; preserve identity and endpoint values |

## Control as visualization

A curve point edits a time/value pair. A graph node changes routing by being moved. A mapping line carries source identity to a destination slot. An orbit point changes coordinates, hence parameters. This is stronger than a conventional control next to an arbitrary visualization: the display tells the user what will change before they touch it.
