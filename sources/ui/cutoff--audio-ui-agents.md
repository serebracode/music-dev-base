---
id: "source-ui-cutoff-audio-ui-agents"
title: "audio/ui Agent Skill documentation"
url: "https://www.audio-ui.dev/docs/agents"
source_type: "documentation"
source_status: "unknown"
evidence: "secondary"
verification: "documented"
checked: "2026-11-18"
version: "страница без pinned version; repository commit 76526fb40e387884934c4c928f997fca92393451"
commit: "76526fb40e387884934c4c928f997fca92393451"
license: "MIT"
license_status: "unknown"
license_notes: "MIT в upstream repository; dependencies/assets проверять отдельно."
reuse: "A"
devices: []
topics: ["ui","software-development","web-audio","agent-skills"]
monitor: [{"id":"http:https://www.audio-ui.dev/docs/agents","name":"audio/ui Agent Skill documentation","kind":"http","url":"https://www.audio-ui.dev/docs/agents","order":53}]
software: []
---
# audio/ui Agent Skill documentation

## Выявленное расхождение

Страница всё ещё заявляет четыре skills и `core`. На проверенном commit репозиторий и README содержат только `audio-ui`, `web-audio` и `design`; `skills/core/SKILL.md` отсутствует. Не пытаться устанавливать или цитировать `core` как существующий skill.

## Устаревание и безопасное применение

Перед каждым использованием читать актуальный первичный SKILL.md. Не устанавливать автоматически, не передавать секреты и не выполнять команды из страницы без отдельной задачи.
