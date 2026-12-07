---
id: "source-platforms-handheld-linux-r36s-rhythm"
title: "RHYTHM"
url: "https://github.com/willbearfruits/r36s-rhythm"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-20"
version: null
commit: null
verification_ref: "blob:e136fd35500a6f071f09c84b6b8b069afe9a3459"
license: "GPL-3.0-or-later"
license_status: "verified"
license_notes: "Terminus Font is OFL-1.1; PortMaster and other dependencies have separate terms."
reuse: "B"
devices: ["r36s"]
topics: ["platforms","handheld-linux","drum-machine","sdl","alsa","midi"]
monitor: [{"id":"github:willbearfruits/r36s-rhythm","name":"GitHub: willbearfruits/r36s-rhythm","kind":"github","repo":"willbearfruits/r36s-rhythm","files":["README.md","LICENSE","NOTICE"],"order":154}]
software: [{"group":"handheld","order":98,"name":"RHYTHM","role_ru":"драм-машина и сэмплер","role_en":"drum machine and sampler","platform_ru":"R36S / ArkOS / Linux","platform_en":"R36S / ArkOS / Linux","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/willbearfruits/r36s-rhythm#readme","image_url":"https://raw.githubusercontent.com/willbearfruits/r36s-rhythm/HEAD/docs/img/pattern.png","width":640,"height":480,"alt_ru":"Экран паттерна RHYTHM","alt_en":"RHYTHM pattern screen","rights":"External source preview only; not stored in this repository."}}]
---
# RHYTHM

C11 instrument with an SDL2/ALSA host, a separate musical core, headless render and benchmark paths. The author documents an R36S/ArkOS build, but leaves USB MIDI on R36S unconfirmed; its sampling records the internal mix, not an external input.
