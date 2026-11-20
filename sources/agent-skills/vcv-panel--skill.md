---
id: "source-agent-skills-vcv-panel-skill"
title: "vcv-panel skill"
url: "https://github.com/gabriel-roth/vcv-panel-gen/blob/1d6632d8812dcb8cf996325ed182ed2f93553ece/skills/vcv-panel/SKILL.md"
source_type: "skill"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "repository commit 1d6632d8812dcb8cf996325ed182ed2f93553ece"
commit: "1d6632d8812dcb8cf996325ed182ed2f93553ece"
license: "MIT"
license_status: "unknown"
license_notes: "MIT для vcv-panel-gen; VCV preview assets и сторонняя графика имеют отдельные условия."
reuse: "A"
devices: []
topics: ["agent-skills","interface-design","vcv-rack","metamodule","svg","tooling"]
monitor: [{"id":"github:gabriel-roth/vcv-panel-gen","name":"GitHub: gabriel-roth/vcv-panel-gen","kind":"github","repo":"gabriel-roth/vcv-panel-gen","files":["README.md","LICENSE","skills/vcv-panel/SKILL.md"],"order":112}]
software: []
---
# vcv-panel skill

## Полезные детали

Требует сначала извлечь реальные controls из module code, рассчитать layout, хранить spec рядом с модулем, запускать check и оценивать panel через preview. Generated SVG не предлагается править вручную.

## Устаревание и безопасное применение

Не разрешать skill придумывать controls. Persistent theme preferences менять только осознанно; перед reuse проверить VCV graphics restrictions.
