---
id: "source-devices-roland-moahbeatlab-404tui"
title: "moahbeatlab/404tui"
url: "https://github.com/moahbeatlab/404tui"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "v0.2.0 (2026-11-11); main 04156c4ae05305cdc1709b3b37308a8cbe9bd8a5 (2026-11-18)"
commit: "04156c4ae05305cdc1709b3b37308a8cbe9bd8a5"
license: "GPL-3.0-or-later"
license_status: "unknown"
license_notes: "GPL-3.0-or-later, класс B; проверить headers, Go dependencies, web assets/fonts и provenance SparkyMK2"
reuse: "B"
devices: ["sp-404mkii"]
topics: ["devices","sp-404mkii","usb","project-formats","midi","sequencer","performance-replay","handheld-linux"]
monitor: [{"id":"github:moahbeatlab/404tui","name":"GitHub: moahbeatlab/404tui","kind":"github","repo":"moahbeatlab/404tui","files":["README.md","CHANGELOG.md","LICENSE","go.mod","docs/architecture.md","docs/ui.md","docs/tools.md","docs/midi.md","docs/unit-messages.md","docs/web.md","docs/handheld.md","docs/replay.md","docs/e2e.md"],"order":143}]
software: [{"group":"roland","order":47,"name":"404tui","role_ru":"project editor, sequencer, sampler tools, replay","role_en":"project editor, sequencer, sampler tools, replay","platform_ru":"desktop, browser, R36S / USB","platform_en":"desktop, browser, R36S / USB","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/moahbeatlab/404tui#readme","image_url":"https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/pc-pads.png","width":1192,"height":704,"alt_ru":"Интерфейс 404tui с пэдами","alt_en":"404tui pads interface","rights":"External source preview only; not stored in this repository."}},{"group":"handheld","order":92,"name":"404tui / sp404h","role_ru":"SP-404 editor/sequencer frontend","role_en":"SP-404 editor/sequencer frontend","platform_ru":"R36S / ArkOS","platform_en":"R36S / ArkOS","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/moahbeatlab/404tui#readme","image_url":"https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/handheld-pads.png","width":640,"height":480,"alt_ru":"404tui на handheld с pad-интерфейсом","alt_en":"404tui handheld pad interface","rights":"External source preview only; not stored in this repository."}}]
---
# moahbeatlab/404tui

## Полезные детали

- `core/Gfx` отделяют musical logic от terminal, handheld и browser backends.
- `proto/device/formats/sim` разделяют wire format, I/O, project/audio formats и tests.
- Есть Euclidean tools, ratchets, probability, LFO, chords, progressions, slicing и MIDI.
- Recorder связывает 24-bit/48 kHz audio с pad/knob/clock/status events; replay объясняет исполнение, но не измеряет spectrum.
- `doctor` — read-only проверка перед write/restore.

## Ограничения и следующий шаг

Upstream сообщает реальную проверку части чтения, MIDI, USB audio и команд; sending/restoring/live editing проверены частично. Это не наш device-verified результат. Начинать с backup, simulator и read-only `doctor`; запись испытывать на отдельном проекте.

