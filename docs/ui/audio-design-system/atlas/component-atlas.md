# Component atlas

| Component | Data semantics | Desktop | Mobile | Embedded |
| --- | --- | --- | --- | --- |
| trajectory | ordered time/value points; stable voice ID | direct edit + inspector | one selected lane | focused segment/value |
| event grid | event ID, time, probability, played/planned | edit cells and playhead | 8–16 visible steps | banked 4–8 steps |
| source→destination | source ID, destination ID, order | drag/reorder + selection | tap source then destination | list + encoder |
| node field | node ID, directed edge, trigger/time | move/select node | focus node + mini-map | focus list |
| orbit surface | two parameters, orbit/velocity | pointer + axis values | touch + axis values | independent encoders |
| meter/ruler | calibrated level/time/peak | read-only diagnostic | compact level | segmented scale |

Each SVG is a constructive specimen, not a library widget. Preserve the semantic state model when reimplementing it.
