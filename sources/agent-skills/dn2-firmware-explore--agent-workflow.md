---
id: "source-agent-skills-dn2-firmware-explore-agent-workflow"
title: "dn2_firmware_explore agent workflow"
url: "https://github.com/angellinares/dn2_firmware_explore/blob/0394bbd627e40c8beb6a39e2ff368dad81d9afc0/AGENTS.md"
source_type: "skill"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "0394bbd627e40c8beb6a39e2ff368dad81d9afc0"
commit: "0394bbd627e40c8beb6a39e2ff368dad81d9afc0"
license: "AGPL-3.0-or-later"
license_status: "unknown"
license_notes: "repository AGPL-3.0-or-later"
reuse: "B"
devices: ["digitone-ii"]
topics: ["agent-skills","firmware-development","agents","testing","hardware-safety"]
monitor: [{"id":"github:angellinares/dn2_firmware_explore","name":"GitHub: angellinares/dn2_firmware_explore","kind":"github","repo":"angellinares/dn2_firmware_explore","files":["README.md","LICENSE","AGENTS.md","CONTRIBUTING.md","THIRD-PARTY.md","pyproject.toml","docs/mods.md","docs/mods-compatibility.md","docs/flashing.md","docs/emulator.md","docs/ele3-format.md","docs/mainos-image.md","docs/drive-storage-research.md","docs/waverider-manual.md","docs/waverider-performance.md","docs/references.md","site/index.html"],"order":124}]
software: []
---
# dn2_firmware_explore agent workflow

## Почему полезно

Это хороший safety pattern для hardware projects: агент готовит code, tests и PR, но физическое flashing и hardware validation остаются у владельца устройства.

## Ограничение

Формального `SKILL.md` в upstream tree не найдено. Не называть эту запись устанавливаемым skill и не переносить repository-specific commands без адаптации.
