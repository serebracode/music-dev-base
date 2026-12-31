---
latest_date: "2026-12-31"
latest_ru: "Добавлены UI-референсы MPC: Skin Studio, экранная графика и Q-Links."
latest_en: "Added MPC UI references: Skin Studio, screen artwork and Q-Links."
---

# Changelog

## 2026-12-31

- Added Open MPC Skin Studio and a UI-only research note on touchscreen layouts, typography, control states, Q-Links and original asset rights; registered source monitoring. No plugin binaries or hardware changes.

## 2026-12-09

- Added Jammr v1.0 as a canonical handheld Linux source: documented controls, looper, PortMaster packaging, MIT core and third-party licence boundaries; registered quarterly monitoring and an external screenshot.

## 2026-12-07

- Selected verified teasers for the software catalogue and for the knowledge-map and hardware rows: a logo for platforms, a device photo or screen capture for devices and firmware, a real screenshot for interfaces; every link was checked through GitHub's image proxy and a browser request, natural sizes are recorded in `software[].preview` so pictures with another aspect ratio are contained instead of stretched.
- Made every README card span the full content width with one teaser-cell width; the generator adds a transparent local spacer because GitHub renders README tables as shrink-to-fit blocks.
## 2026-12-06

- Added decks4all with source-specific architecture, UI, audio, MIDI, licensing and compatibility notes and quarterly monitoring.

## 2026-12-03

- Added Rackears as a secondary discovery source, linked existing device research, and registered its Custom Code page for quarterly monitoring.

## 2026-11-21

- Replaced the generated software tables with vertically ordered cards: independent semantic SVG previews, purpose, canonical link, platform-family pill and reuse pill; root navigation and device lists use the same left-preview/right-description pattern.
- Added Frond Grid as a proprietary interface reference and distilled its state-visualization patterns into an implementation contract for agents.
- Added the public product/EULA endpoints to quarterly monitoring; recorded reuse `D` and an explicit no-copy/no-reverse-engineering boundary.
- Added canonical Drive source cards for Digitone II LXR-02 Engines, Song Mode Augmented and Tracker 16 beta.
- Recorded a read-only ELE3/SysEx container inspection, exact artifact hashes, integrity findings and the limits of comparison without an exact stock 1.10E baseline.
- Kept firmware images and closed beta archives outside the repository; no installer, launcher, flash or device action was run.

## 2026-11-20

- Added the R36S research map: ten canonical source cards, platform/development/hardware/music/validation/comparison documents, and monitored upstreams.
- Kept firmware, DTB and other reference binaries out of the knowledge base; their rights and board-specific risks are recorded instead.
- Updated ECHOFIELD licence evidence to MIT from its root LICENSE and documented its USB-recording limitation.
- Converted 165 existing source cards to a fixed YAML-frontmatter schema.
- Added four canonical official-source cards required by the generated software catalogue and monitoring registry.
- Added deterministic generation for the RU/EN software catalogue, source catalogue, `catalog.json` and `maintenance/sources.json`.
- Added push/PR validation for metadata, duplicate URLs, relative links and stale generated artifacts.
- Preserved the README state banner as generated output because it is part of the repository dashboard.

