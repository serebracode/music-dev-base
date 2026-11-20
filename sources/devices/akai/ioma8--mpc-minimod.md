# ioma8/mpc-minimod

- **URL:** https://github.com/ioma8/mpc-minimod
- **Проверенный commit:** `0a29d662de807bc6ae000d8bd99839520aff5597` (2026-11-18).
- **Тип:** Rust mod и исследовательский набор для Akai MPC Sample поверх `mpc-sample-sdk`.
- **Лицензия:** MIT для репозитория; bundled projects, WAV/audio fixtures, dependencies и сторонние assets требуют отдельного audit.
- **Reuse:** **A — permissive donor** для MIT-кода после per-file/dependency проверки.
- **Проверено:** 2026-11-19; README, LICENSE и документированное дерево. Код и устройство не запускались.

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
