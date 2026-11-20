---
id: "source-agent-skills-elekloader-doc-hygiene"
title: "elekloader doc-hygiene skill"
url: "https://github.com/elekloader/elekloader/blob/f20ffda0a9d3ac008b7285ab01ca4dd8da58341f/.claude/skills/doc-hygiene/SKILL.md"
source_type: "skill"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "repository commit f20ffda0a9d3ac008b7285ab01ca4dd8da58341f"
commit: "f20ffda0a9d3ac008b7285ab01ca4dd8da58341f"
license: "GPL-2.0-only"
license_status: "unknown"
license_notes: "repository GPL-2.0; reuse текста или script требует GPL-compatible решения и сохранения условий."
reuse: "B"
devices: []
topics: ["agent-skills","documentation","agents","knowledge-architecture","link-audit"]
monitor: [{"id":"github:elekloader/elekloader","name":"GitHub: elekloader/elekloader","kind":"github","repo":"elekloader/elekloader","files":["README.md","CHANGELOG.md","LICENSE",".claude/skills/doc-hygiene/SKILL.md",".claude/skills/doc-hygiene/scripts/doc_audit.py","AGENTS.md"],"order":14}]
software: []
---
# elekloader doc-hygiene skill

## Что переносимо как принцип

Один факт должен иметь одно каноническое место; README и AGENTS не превращаются во вторую wiki; reference описывает текущее состояние, а chronology и investigation logs хранятся отдельно; broken links и рост документации проверяются автоматически.

## Ограничение

Это внутренний skill elekloader. Его paths, budgets и команды нельзя запускать в music-dev-base без отдельной адаптации. В нашу базу переносится анализ подхода, а не GPL script.
