---
id: "source-ui-frond-grid"
title: "Frond Grid — experimental plug-in interfaces"
url: "https://frondgrid.com/"
source_type: "documentation"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-13"
version: "public catalogue (21 products), product pages and EULA reviewed 2026-12-13"
commit: null
verification_ref: "Public catalogue directly inspected: RECURRENCE, WEFT, PULSARET, GEAR FLOOR, BUBBLE STUDIO, PSI, RELAY, FLOW, CUT, HALT, COLONY, SPRIG, MOSAIC, MACH ORBIT, MERGER, ODD PARTS, STIPPLE, FIELD, MAGMA, BUTTERFLY and SIX MATERIALS; selected product pages and browser demo reviewed; EULA checked"
license: "LicenseRef-Frond-Grid-EULA"
license_status: "custom"
license_notes: "Commercial personal, non-transferable licence. The EULA prohibits sharing, reverse engineering, decompiling or modifying the software, and redistribution of bundled sounds, presets, patterns and images. It names JUCE and several third-party components, but their rights do not grant rights to Frond Grid product code or assets."
reuse: "D"
devices: []
topics: ["ui","desktop-ui","mobile-ui","sound-visualization","direct-manipulation","plugin-ui","generative-music"]
monitor: [{"id":"http:frond-grid","name":"Frond Grid: product and interface reference","kind":"http","url":"https://frondgrid.com/","order":159},{"id":"http:frond-grid-eula","name":"Frond Grid: EULA","kind":"http","url":"https://frondgrid.com/legal/eula/","order":160}]
software: [{"group":"desktop-ui","order":16,"name":"Frond Grid plug-ins","role_ru":"закрытые desktop plug-ins; reference для UI и визуализации состояния","role_en":"closed desktop plug-ins; UI and state-visualization reference","summary_ru":"Набор закрытых plug-ins, где музыкальное состояние показано через карту, кривые, орбиты и симуляции. Это reference для семантики визуализации; не донор кода, графики или терминов.","summary_en":"Closed plug-ins that display musical state as maps, curves, orbits and simulations. A reference for visualization semantics, not a source of code, graphics or terminology.","platform_ru":"macOS/Windows, AU/VST3/standalone (зависит от продукта)","platform_en":"macOS/Windows, AU/VST3/standalone (varies by product)","reuse":"D","preview":{"status":"pending","source_url":"https://frondgrid.com/relay/#screens","image_url":null,"alt_ru":"Официальные экраны RELAY","alt_en":"Official RELAY screens","rights":"Frond Grid EULA prohibits redistribution of bundled images. Keep an external official link only unless the rights holder grants permission."}}]
---

# Frond Grid — расширенный интерфейсный reference

Карточка отражает аудит последнего исследования от 13 декабря 2026 года. Frond Grid используется только как наблюдаемый reference для проектирования музыкальных интерфейсов; это не донор кода, графики, шрифтов, терминов или bundled assets.

## Прикладной результат

[Signal Lattice](../../docs/ui/audio-design-system/README.md) — самостоятельная дизайн-система: измерения по 11 публичным экранам, переиспользуемые компоненты, четыре схемы сборки и инструкция для Figma. Исходная карточка остаётся канонической записью об источнике; отдельная копия внешнего источника не создаётся.

## Что проверено

Публичный каталог и экраны 21 продуктов: **RECURRENCE, WEFT, PULSARET, GEAR FLOOR, BUBBLE STUDIO, PSI, RELAY, FLOW, CUT, HALT, COLONY, SPRIG, MOSAIC, MACH ORBIT, MERGER, ODD PARTS, STIPPLE, FIELD, MAGMA, BUTTERFLY, SIX MATERIALS**. Выборочно просмотрены product pages и browser demo; отдельно проверена EULA.

## Три семейства графики

- **Score field** — редактируемое время, voice leading, события, waveform и source→destination mapping. Основа: линии, lanes, bars, trajectories; у каждого голоса, slice и event должна быть стабильная идентичность.
- **Instrument field** — spatial field, где nodes, cells, орбиты и жесты являются самим инструментом. Пространственное управление допустимо только когда координаты или связи реально меняют музыкальное поведение.
- **Technical display** — плотная панельная среда для параметров и DSP-диагностики: rulers, meters, scopes, numerical readouts. Плотность допустима, но активный сигнал и иерархия должны сохраняться при увеличении 200%.

Одно приложение может сочетать семейства, но каждая поверхность должна иметь одну управляющую грамматику.

## Наблюдаемые паттерны, пригодные для собственной реализации

| Задача | Паттерн | Что должно быть явно видно |
| --- | --- | --- |
| Generative sequencer / routing | Network map (RELAY) | тип и направление node, маршрут, время до следующего события, active/disabled, selected node |
| Voice leading / automation | Editable trajectories (FLOW) | x = musical time, y = pitch/parameter, stable voice ID, undo/redo, A/B |
| Gesture control | 2D orbit (WEFT) | смысл обеих осей, hold/spring-back, keyboard/touch path |
| Slice rearrangement | Source→destination mapping (CUT) | исходный и новый порядок, active slice, grid/bar scope, reproducible seed |
| Timbre selection | Timbre map (MOSAIC) | координаты/дескрипторы, role, source, candidate, distance/variation |
| Stochastic events | Planned vs played marks (FIELD) | event ID, scheduled/played/cancelled, time, source, chance |
| Physical/rule system | Simulation as instrument (BUBBLE STUDIO, COLONY) | object→sound mapping, seed, reset, freeze, CPU/voice limit |
| DSP explanation | Linked diagnostics (ODD PARTS) | выбранная сущность общая для circuit, SAND, FLOW, V×I и SPECTRUM; axes/units |

## Рабочий контракт для агента

Перед реализацией агент фиксирует:

1. primary surface: graph, curve, event timeline, grid, map или signal;
2. state legend: что кодируют shape, position, edge, opacity, colour и motion;
3. inspector: значения выбранного объекта и units рядом с поверхностью;
4. temporal truth: current playhead/event, future plan и persisted result;
5. recovery: seed, undo/redo, snapshots и reset;
6. performance budget: render updates не попадают в audio thread; визуал упрощается или ограничивается раньше, чем страдает звук.

Типовая композиция: **state surface → local operations → compact parameters → transport/status**. Основная поверхность занимает примерно 55–75% визуального веса; inspector находится рядом, а не в отдельном modal window.

## Для mobile и firmware

Не переносить desktop canvas целиком. Оставить одну semantic surface и одновременно показывать selection, critical status и один detail layer. Node graph превращается в focusable list/mini-map, curves — в одну выбранную lane, dense diagnostics — в переключаемые modes. Selected parameter, value, modulation source и playback state должны быть читаемы без pointer hover.

## Графическая анатомия

Наблюдаемые элементы: compact sans labels, узкие technical captions, tabular numeric columns, circular nodes, rectangular events, hairline grids, ticked connections и outline future states. Цвет — структурный сигнал, а не декоративная палитра: neutral ground, active/data-family accent, отдельный warning. Для essential states opacity не должна быть единственным различием.

## Права и граница

EULA запрещает reverse engineering/decompiling/modifying, распространение software и извлечение bundled assets. Не копировать код, SVG, шрифты, изображения, sound/preset assets или интерфейс пиксель-в-пиксель. Собственная реализация должна иметь независимые code, graphics и terminology.

Подробные версии: [RU-исследование](../../docs/ui/frond-grid-state-visualization.md) · [EN-исследование](../../docs/ui/frond-grid-state-visualization.en.md) · [визуальный аудит и атлас](../../docs/ui/audio-design-system/research/visual-audit.md).
