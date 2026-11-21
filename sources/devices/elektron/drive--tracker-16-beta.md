---
id: "source-devices-elektron-drive-tracker-16-beta"
title: "Tracker 16 0.16.0-beta.9 for Bitwig Studio"
url: "https://drive.google.com/file/d/1z9onxC3gTG8CIwspMP2dIX3LWmqJZJ4z/view"
source_type: "release"
source_status: "unknown"
evidence: "primary"
verification: "locally-verified"
checked: "2026-11-21"
version: "0.16.0-beta.9"
commit: null
verification_ref: "SHA-256 786b917b5693a7357a9cad4500e2378ac84b146ac700061d03bf12c1f5f5707f; archive listing and bundled text inspected statically on 2026-11-21"
license: "NOASSERTION"
license_status: "unknown"
license_notes: "Private experimental beta. No redistribution or reuse grant was supplied. The archive contains unsigned macOS shell launchers and a version-specific Bitwig module installer; it is a reference, not an installation artifact for this base."
reuse: "D"
devices: []
topics: ["bitwig","tracker","sequencer","ui","plugin"]
monitor: [{"id":"http:drive-tracker-16-beta","name":"Google Drive: Tracker 16 beta","kind":"http","url":"https://drive.google.com/file/d/1z9onxC3gTG8CIwspMP2dIX3LWmqJZJ4z/view","order":156}]
software: [{"group":"desktop-ui","order":15,"name":"Tracker 16 beta","role_ru":"Note Grid tracker/sequencer (справочный закрытый beta-проект)","role_en":"Note Grid tracker/sequencer (closed beta reference)","platform_ru":"macOS Apple Silicon / Bitwig Studio 6.1–6.1.5","platform_en":"macOS Apple Silicon / Bitwig Studio 6.1–6.1.5","reuse":"D"}]
---
# Tracker 16 0.16.0-beta.9 for Bitwig Studio

## Проверенное содержимое

Архив содержит macOS installer/launcher, Bitwig extension loader и version-specific `.bwmodule` payload для Bitwig Studio 6.1–6.1.5. По `README` и guide это экспериментальный monophonic Note Grid tracker: 16 patterns, до 16 rows, шесть FX-slots на row, pattern sequence, два phase inputs и шесть Gate/Pitch outputs. Он не генерирует audio сам, а выдаёт notes/MIDI/grid signals.

## Граница безопасности и прав

Архив разобран статически; команды установки и launcher не запускались. Он рассчитан на изменение module/extension paths выбранной установки Bitwig и содержит неподписанные shell launchers. Лицензия и право на копирование не предоставлены — не использовать как donor и не хранить archive в базе.
