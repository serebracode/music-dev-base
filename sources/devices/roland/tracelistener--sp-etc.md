---
id: "source-devices-roland-tracelistener-sp-etc"
title: "tracelistener/SP-ETC"
url: "https://github.com/tracelistener/SP-ETC"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "Sound Generator + Kits v9.53; commit 95aa2cb3d388ccf627c6276120a025a98c256307; включает DOOM OS 0.6.1 ED5E и принимает только чистый Roland 5.52 APP1."
commit: "95aa2cb3d388ccf627c6276120a025a98c256307"
license: "MIT"
license_status: "unknown"
license_notes: "repository MIT; DOOM OS copyright сохранён. FX deep-edit table получен из MIT-licensed DM-404 и указан в THIRD-PARTY-NOTICES."
reuse: "?"
devices: ["sp-404mkii"]
topics: ["devices","roland","sp-404mkii","doom-os","synth","kits","guitar-synth","midi","effects"]
monitor: [{"id":"github:tracelistener/sp-etc","name":"GitHub: tracelistener/SP-ETC","kind":"github","repo":"tracelistener/SP-ETC","files":["README.md","CHANGELOG.md","LICENSE","THIRD-PARTY-NOTICES.md","synth/GUITAR_SYNTH.md","synth/KITS_MIDI.md","synth/FX_DEEP_EDIT.md"],"order":37}]
software: [{"group":"roland","order":42,"name":"SP-ETC","role_ru":"sound generator, synth kits, MIDI","role_en":"sound generator, synth kits, MIDI","platform_ru":"SP-404MKII / DOOM OS","platform_en":"SP-404MKII / DOOM OS","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/tracelistener/SP-ETC#readme","image_url":"https://raw.githubusercontent.com/tracelistener/SP-ETC/HEAD/manual/img/doomos-ctrl-cheatsheet.png","width":2560,"height":1440,"alt_ru":"Главный экран SP-ETC","alt_en":"SP-ETC main screen","rights":"External source preview only; not stored in this repository."}}]
---
# tracelistener/SP-ETC

## Проверенный статус

Нового релиза после v9.53 не найдено. Последний upstream commit датирован 2026-11-12. README и CHANGELOG подтверждают четыре voices, 13 kits, guitar synth, MIDI in/out, pad tools, hidden FX и bundled DOOM OS 0.6.1. Exact combined build v9.53 в changelog обозначен как ещё не hardware-verified.

## Связь

- [опубликованный patcher и документация](tracelistener--sp-etc-site.md)
- [технический срез v9.53](../../../docs/devices/sp-404mkii/sp-etc-v9-53.md)
- [альтернативные firmware](../../../docs/devices/sp-404mkii/alternative-firmware.md)
