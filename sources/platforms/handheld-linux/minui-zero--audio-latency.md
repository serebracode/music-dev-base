---
id: "source-platforms-handheld-linux-minui-zero-audio-latency"
title: "MinUI-Zero audio latency decisions"
url: "https://github.com/Zero-Labs-CFW/MinUI-Zero/blob/main/docs/DECISIONS.md"
source_type: "source-code"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "commit 297d3b6eeb81fc834748ad272659501b8086a610"
commit: "297d3b6eeb81fc834748ad272659501b8086a610"
license: "NOASSERTION"
license_status: "missing"
license_notes: "LICENSE в корне не найден при проверке 2026-11-18"
reuse: "B"
devices: ["trimui-brick"]
topics: ["platforms","trimui-brick","brick-pro","playback-latency"]
monitor: [{"id":"github:zero-labs-cfw/minui-zero","name":"GitHub: Zero-Labs-CFW/MinUI-Zero","kind":"github","repo":"Zero-Labs-CFW/MinUI-Zero","files":["README.md","CHANGELOG.md","LICENSE","docs/DECISIONS.md"],"order":91}]
software: [{"group":"handheld","order":72,"name":"MinUI-Zero","role_ru":"handheld OS/runtime","role_en":"handheld OS/runtime","platform_ru":"constrained handhelds","platform_en":"constrained handhelds","reuse":"B"}]
---
# MinUI-Zero audio latency decisions

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Это не MIDI-to-sound, не live monitoring и не round-trip latency будущего синтезатора.
