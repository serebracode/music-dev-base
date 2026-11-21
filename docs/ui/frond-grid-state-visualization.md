# Frond Grid: рабочие паттерны визуализации музыкального состояния

Источник: [карточка Frond Grid](../../sources/ui/frond-grid.md). Проверено 2026-11-21 по публичным product pages и EULA. Это анализ наблюдаемых интерфейсных приёмов; код, графика и assets не извлекаются.

## Главный принцип

Визуальный объект должен быть одновременно моделью процесса, его текущим состоянием и прямым способом изменить это состояние. Если график не отвечает хотя бы на один из вопросов «что происходит?», «что изменится сейчас?» или «где я могу вмешаться?» — не добавлять его как декоративный visualizer.

## Карта применимых представлений

| Задача | Наблюдаемый паттерн | Минимальная семантика для собственной реализации |
| --- | --- | --- |
| Генеративный sequencer / routing | **Network map** в RELAY: nodes — voices/drums, links — next-event routes, ticks on a link — delay, arc on node — charge/trigger | node type, direction, time-to-next-event, active/disabled state, selected node; drag меняет topology, а не только позицию |
| Voice leading / automation | **Editable trajectories** в FLOW: lines — individual voices across chords; user drags/adds points | x = musical time/transition, y = pitch/parameter, stable voice ID, shared notes remain stationary; undo/redo and A/B comparison обязательны |
| Gesture control | **2D orbit** в WEFT: one line is grabbed; horizontal and vertical motion change distinct dimensions | label both axes or explain them in focused help; spring-back/hold behaviour explicit; pointer gesture has keyboard/touch path |
| Slice rearrangement | **Source → destination mapping** в CUT: waveform and lines show where each slice now plays | original order, resulting order, active slice and grid/bar scope; visible seed when randomisation is reproducible |
| Timbre selection | **Timbre map** в MOSAIC: roles are ordered by brightness, point selection chooses a sound | documented coordinates/descriptors, current role, source/selected candidate and distance/variation; no unlabelled aesthetic cloud presented as analysis |
| Event density / stochastic layer | **Planned vs played marks** in FIELD: played boxes, queued hollow boxes, grid/ring/spatial views of the same events | event ID, scheduled/played/cancelled state, time, source and chance; views read shared state, not independently randomise |
| Physical or rule-based system | **Simulation as instrument** in BUBBLE STUDIO and COLONY: bubbles/cells are directly touched and their dynamics make sound | object-property-to-sound mapping, reset/seed/freeze, CPU/voice limit, and live-vs-recorded distinction |
| Technical DSP explanation | **Linked diagnostics** in ODD PARTS: SAND, FLOW, V×I and SPECTRUM coexist with selected circuit part | one selected entity shared across views; named axes/units where applicable; diagnostic visual does not prove sound quality |

## Desktop plug-in contract

RELAY gives a concrete hierarchy: main state surface dominates; a compact inspector exposes selected values; a small operation/rule strip stays close to the surface; transport/performance state remains visible. Reuse the hierarchy, not the appearance.

Before implementation, an agent must state:

- **Primary surface** — graph, curve, event timeline, grid, or map.
- **State legend** — what shape, position, edge, opacity, colour or motion encodes; do not overload a channel with unrelated meanings.
- **Inspector** — selected-object parameters and units, without duplicating every global control.
- **Temporal truth** — current playhead/event versus future plan versus persisted result.
- **Recovery** — seed, undo/redo, snapshots and reset semantics, especially for chance and simulation.
- **Performance budget** — render-rate updates remain separate from the audio thread; simplify/cap visuals before they threaten audio.

## Mobile и firmware

Не переносить desktop canvas целиком. Оставить одну semantic surface, но одновременно показывать только selection, critical status и один detail layer. Node graph становится focusable list/mini-map; curves — one selected lane; dense diagnostics — переключаемые modes. В firmware selected parameter, value, source of modulation and playback state должны быть читаемы без pointer hover.

## Лицензионная граница

Frond Grid — коммерческий reference, reuse `D`. Его EULA запрещает декомпиляцию/модификацию и распространение software/assets. Агент может брать только абстрактные design requirements; implementation использует собственные visuals и отдельно лицензированные UI/DSP libraries.
