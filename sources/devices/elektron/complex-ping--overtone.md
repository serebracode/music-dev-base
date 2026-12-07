---
id: "source-devices-elektron-complex-ping-overtone"
title: "complex-ping/overtone"
url: "https://github.com/complex-ping/overtone"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "release 1.6 (2026-11-16), commit 8e56e1b1db1f32a8a69d4a8055e0d57ea4296035"
commit: "8e56e1b1db1f32a8a69d4a8055e0d57ea4296035"
license: "AGPL-3.0-or-later"
license_status: "unknown"
license_notes: "AGPL-3.0-or-later; credits/ports проверять отдельно; firmware Elektron не распространяется"
reuse: "B"
devices: ["digitone-ii"]
topics: ["devices","digitone-ii","os-1-12","machines","inserts","modulation","sequencing"]
monitor: [{"id":"github:complex-ping/overtone","name":"GitHub: complex-ping/overtone","kind":"github","repo":"complex-ping/overtone","files":["README.md","LICENSE","index.html","patcher/patch.py","patcher/packs/index.json","patcher/packs/Overtone-1.6.json"],"order":17}]
software: [{"group":"elektron","order":26,"name":"Overtone 1.6","role_ru":"custom firmware: synths, effects, sequencing","role_en":"custom firmware: synths, effects, sequencing","platform_ru":"Digitone II OS 1.12","platform_en":"Digitone II OS 1.12","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/complex-ping/overtone#readme","image_url":"https://raw.githubusercontent.com/complex-ping/overtone/HEAD/docs/img/sophie-1.png","width":768,"height":384,"alt_ru":"Страница синтезатора Overtone на экране Digitone II","alt_en":"Overtone synth page on the Digitone II screen","rights":"External source preview only; not stored in this repository."}}]
---
# complex-ping/overtone

## Evidence

Pack 1.6 фиксирует stock и output SHA-256. Upstream заявляет emulator suites на real MAIN OS и SHARC DSP. README отдельно подтверждает full device checks для 1.4; exact 1.6 нельзя автоматически считать столь же hardware-verified.

## Ограничения

Overbridge не знает новых names/ranges; stock project round-trip не проверен; GROOVE заменяет swing; heavy machines и inserts могут перегрузить DSP.
