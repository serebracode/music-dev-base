---
id: "source-devices-akai-ioma8-mpc-minimod"
title: "ioma8/mpc-minimod"
url: "https://github.com/ioma8/mpc-minimod"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "0a29d662de807bc6ae000d8bd99839520aff5597 (2026-11-18)."
commit: "0a29d662de807bc6ae000d8bd99839520aff5597"
license: "MIT"
license_status: "unknown"
license_notes: "MIT для репозитория; bundled projects, WAV/audio fixtures, dependencies и сторонние assets требуют отдельного audit."
reuse: "A"
devices: ["mpc-one-g2","mpc-sample"]
topics: ["devices"]
monitor: [{"id":"github:ioma8/mpc-minimod","name":"GitHub: ioma8/mpc-minimod","kind":"github","repo":"ioma8/mpc-minimod","files":["README.md","LICENSE","DESIGN.md","PRODUCT.md","HANDOFF.md","HYPOTHESES.csv","RELEASE-NOTES.md","docs/RUST-PORT.md","converter/docs/DEVICE-PROBE.md","converter/docs/FINDINGS.md","converter/docs/FORMAT.md"],"order":146}]
software: [{"group":"akai","order":57,"name":"MiniMod","role_ru":"Rust mod, DSP/sample utility, converter/research","role_en":"Rust mod, DSP/sample utility and converter/research","platform_ru":"MPC Sample","platform_en":"MPC Sample","reuse":"A","preview":{"status":"verified-external","source_url":"https://github.com/ioma8/mpc-minimod","image_url":"https://img.youtube.com/vi/bnnkfryecPY/maxresdefault.jpg","width":1280,"height":720,"alt_ru":"MPC Sample на столе с экраном AutoTrim из MiniMod","alt_en":"MPC Sample on a table showing the MiniMod AutoTrim screen","rights":"External source preview only; not stored in this repository."}}]
---
# ioma8/mpc-minimod

## Что содержит

MiniMod исследует AutoTrim, recent samples, chopping, effects, synth, looper и optional voice dictation. Важны не только функции, но и инженерные материалы: `DESIGN.md`, `PRODUCT.md`, `HANDOFF.md`, `HYPOTHESES.csv`, release notes, Rust port и тестовый workflow.

Каталог `converter/` содержит отдельное направление по преобразованию MPC projects в per-pad stems: device probe, findings, format notes и тестовые fixtures. Это сильный источник по форматам, воспроизводимым гипотезам, device probing и разделению host-side converter от device-side mod.

## Границы

- Целевая платформа — MPC Sample; это не доказательство совместимости с MPC One G2.
- MIT LICENSE не следует автоматически переносить на samples, generated projects, SDK, dependencies или внешние модели/сервисы.
- Любые device writes, install и voice/network features требуют отдельного разрешения и тестового плана.

## Связи

- [Индекс Akai](README.md)
- [Примеры музыкального ПО](../../../docs/software-examples/README.md)
- [Лицензии и доноры](../../../docs/software-examples/licensing-and-donors.md)

