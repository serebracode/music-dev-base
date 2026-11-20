---
id: "source-agent-skills-complex-ping-digitone-2-modding-skill"
title: "digitone-2-modding-skill"
url: "https://github.com/complex-ping/digitone-2-modding-skill/blob/bf003cf2a5b8f51d4bb8030f77fba9a02931a810/skills/digitone-2-modding-skill/SKILL.md"
source_type: "skill"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "repository commit bf003cf2a5b8f51d4bb8030f77fba9a02931a810"
commit: "bf003cf2a5b8f51d4bb8030f77fba9a02931a810"
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "основной repository MIT; digikit-derived files GPL-2.0, см. THIRD-PARTY; firmware Elektron не включена"
reuse: "C"
devices: ["digitone-ii"]
topics: ["agent-skills","digitone-ii","firmware","coldfire","sharc","emulators","flashing"]
monitor: [{"id":"github:complex-ping/digitone-2-modding-skill","name":"GitHub: complex-ping/digitone-2-modding-skill","kind":"github","repo":"complex-ping/digitone-2-modding-skill","files":["README.md","LICENSE","THIRD-PARTY.md","skills/digitone-2-modding-skill/SKILL.md","skills/digitone-2-modding-skill/references/setup.md","skills/digitone-2-modding-skill/references/firmware.md","skills/digitone-2-modding-skill/references/coldfire.md","skills/digitone-2-modding-skill/references/sharc.md","skills/digitone-2-modding-skill/references/emulators.md","skills/digitone-2-modding-skill/references/workflow.md"],"order":127}]
software: []
---
# digitone-2-modding-skill

## Полезные правила

Spec first; failing emulator test before fix; stock control in the same run; emulator plus static checks before flash; one named image with checksum; stop and restate evidence after two failed flashes; distinguish voices from tracks; never read uninitialised DDR; keep stock recovery image.

## Безопасное применение

Skill сам содержит flashing commands, но наша база не разрешает агенту самостоятельно flash устройство. Setup может clone/install dependencies только после отдельного согласования. Skill целится в OS 1.11, тогда как Overtone 1.6 — OS 1.12; нельзя переносить addresses/hooks без port audit.
