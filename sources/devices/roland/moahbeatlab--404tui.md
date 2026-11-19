# moahbeatlab/404tui

- **URL:** https://github.com/moahbeatlab/404tui
- **Автор / организация:** moahbeatlab; protocol work derived from TuscanPL/SparkyMK2
- **Тип:** repository; CLI/TUI; local web UI; research tool
- **Раздел и теги:** SP-404MKII; USB; project formats; MIDI; sequencer; performance replay; handheld Linux
- **Задача:** управление SP-404MKII, offline project editing и переносимый музыкальный UI
- **Краткое содержание:** Go-port SparkyMK2 с TUI/CLI, simulator, offline projects, sequencer, slicing, MIDI, pattern generators, phone UI и audio+event replay.
- **Статус знаний:** по upstream; локально и на устройстве не запускалось
- **Доступность:** публичный repository и releases
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** просмотрены README, LICENSE, CHANGELOG и docs: architecture, UI/web, unit messages, handheld, replay, tests; release и commit сверены через GitHub API
- **Версия / tag / commit:** v0.2.0 (2026-11-11); main `04156c4ae05305cdc1709b3b37308a8cbe9bd8a5` (2026-11-18)
- **Лицензия / условия:** GPL-3.0-or-later, класс B; проверить headers, Go dependencies, web assets/fonts и provenance SparkyMK2
- **Язык / платформы / зависимости:** Go; Linux/macOS/Windows; Linux arm64; R36S/ArkOS; browser companion; ffmpeg + Chromium-family browser для video
- **Устройство / прошивка / транспорт:** SP-404MKII; USB serial `0582:02e7`, MIDI и USB audio по upstream; firmware прогона unit-messages не указана
- **Связанные записи:** [выжимка](../../../docs/devices/sp-404mkii/404tui.md), [handheld](../../../docs/platforms/handheld-linux/apps-and-porting.md), [визуализация](../../../docs/research/sound-visualization.md)

## Полезные детали

- `core/Gfx` отделяют musical logic от terminal, handheld и browser backends.
- `proto/device/formats/sim` разделяют wire format, I/O, project/audio formats и tests.
- Есть Euclidean tools, ratchets, probability, LFO, chords, progressions, slicing и MIDI.
- Recorder связывает 24-bit/48 kHz audio с pad/knob/clock/status events; replay объясняет исполнение, но не измеряет spectrum.
- `doctor` — read-only проверка перед write/restore.

## Ограничения и следующий шаг

Upstream сообщает реальную проверку части чтения, MIDI, USB audio и команд; sending/restoring/live editing проверены частично. Это не наш device-verified результат. Начинать с backup, simulator и read-only `doctor`; запись испытывать на отдельном проекте.
