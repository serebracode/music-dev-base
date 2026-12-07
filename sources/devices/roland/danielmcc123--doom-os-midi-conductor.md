---
id: "source-devices-roland-danielmcc123-doom-os-midi-conductor"
title: "danielmcc123/doom-os-midi-conductor"
url: "https://github.com/danielmcc123/doom-os-midi-conductor"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-17"
version: "актуальная README описывает DOOM OS 0.7.4 build 651C на Roland 5.52; patcher принимает только original 5.52 APP1."
commit: null
verification_ref: "blob:ecf56d2eb8e396f9bfb3934ab72cae02c5351cf2"
license: "NOASSERTION"
license_status: "unknown"
license_notes: "PolyForm Shield 1.0.0 для собственных частей; DOOM OS используется с permission, условия версий различаются."
reuse: "?"
devices: ["sp-404mkii"]
topics: ["devices","roland","sp-404mkii","doom-os","midi","cc","sequencer","routing"]
monitor: [{"id":"github:danielmcc123/doom-os-midi-conductor","name":"GitHub: danielmcc123/doom-os-midi-conductor","kind":"github","repo":"danielmcc123/doom-os-midi-conductor","files":["README.md","CHANGELOG.md","LICENSE"],"order":38}]
software: [{"group":"roland","order":43,"name":"MIDI Conductor","role_ru":"MIDI sequencer/controller firmware","role_en":"MIDI sequencer/controller firmware","platform_ru":"SP-404MKII","platform_en":"SP-404MKII","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/danielmcc123/doom-os-midi-conductor#readme","image_url":"https://raw.githubusercontent.com/danielmcc123/doom-os-midi-conductor/HEAD/images/ccmap-range.png","width":804,"height":420,"alt_ru":"Таблица CC MAP в MIDI Conductor","alt_en":"MIDI Conductor CC MAP table","rights":"External source preview only; not stored in this repository."}}]
---
# danielmcc123/doom-os-midi-conductor

## Полезное

Преобразует SP в MIDI sequencer: tracks отправляют notes, piano roll, 36 CC dials, recorded CC moves, MIDI FX, device definitions и project-level routing. Особенно полезен для изучения UX контроля внешних устройств с pad-based interface.

## Связь

- [Альтернативные firmware](../../../docs/devices/sp-404mkii/alternative-firmware.md)
- [индекс Roland](README.md)
