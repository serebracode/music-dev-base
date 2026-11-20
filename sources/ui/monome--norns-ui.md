---
id: "source-ui-monome-norns-ui"
title: "monome norns UI library"
url: "https://monome.org/docs/norns/reference/lib/ui"
source_type: "documentation"
source_status: "unknown"
evidence: "official"
verification: "documented"
checked: "2026-11-17"
version: "не указан"
commit: null
license: "NOASSERTION"
license_status: "unknown"
license_notes: "не проверено; не копировать реализацию без отдельной проверки."
reuse: "?"
devices: ["norns"]
topics: ["ui","firmware-ui","norns"]
monitor: [{"id":"http:https://monome.org/docs/norns/reference/lib/ui","name":"monome norns UI library reference","kind":"http","url":"https://monome.org/docs/norns/reference/lib/ui","order":52}]
software: [{"group":"norns","order":94,"name":"norns UI library","role_ru":"device-native UI toolkit","role_en":"device-native UI toolkit","platform_ru":"norns / Lua","platform_en":"norns / Lua","reuse":"?"}]
---
# monome norns UI library

## Полезные детали

Для собственной design system полезно отделить семантические элементы (page/list/dial/message/playback state) от renderer и физического controller mapping.

## Ограничения и следующий шаг

Не выдавать API за кроссплатформенный standard. При адаптации проверить redraw budget и поведение focus/edit на целевом железе.
