---
id: "source-devices-elektron-complex-ping-overtone-site"
title: "Overtone Builder"
url: "https://complex-ping.github.io/overtone/"
source_type: "web-page"
source_status: "unknown"
evidence: "secondary"
verification: "documented"
checked: "2026-11-19"
version: "Overtone 1.6, repository commit 8e56e1b1db1f32a8a69d4a8055e0d57ea4296035"
commit: "8e56e1b1db1f32a8a69d4a8055e0d57ea4296035"
license: "AGPL-3.0-or-later"
license_status: "unknown"
license_notes: "AGPL-3.0-or-later; пользователь предоставляет stock firmware"
reuse: "B"
devices: ["digitone-ii"]
topics: ["devices","digitone-ii","browser-patcher","verified-output","local-processing"]
monitor: [{"id":"http:https://complex-ping.github.io/overtone/","name":"Overtone Builder","kind":"http","url":"https://complex-ping.github.io/overtone/","order":126}]
software: [{"group":"elektron","order":27,"name":"Overtone Builder","role_ru":"local firmware builder","role_en":"local firmware builder","platform_ru":"browser","platform_en":"browser","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/complex-ping/overtone#readme","image_url":"https://raw.githubusercontent.com/complex-ping/overtone/HEAD/docs/img/md-1.png","width":768,"height":384,"alt_ru":"Страница параметров Overtone: PITCH, DEC, RMP, ADEC","alt_en":"Overtone parameter page: PITCH, DEC, RMP, ADEC","rights":"External source preview only; not stored in this repository."}}]
---
# Overtone Builder

## UI-паттерн

Хороший пример safe firmware UI: numbered steps, explicit stock-version gate, local-only processing, visible verification и download только проверенного artifact.
