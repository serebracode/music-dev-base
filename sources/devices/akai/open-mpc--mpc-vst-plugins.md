---
id: "source-devices-akai-open-mpc-mpc-vst-plugins"
title: "Open MPC — Skin Studio"
url: "https://github.com/open-mpc/mpc-vst-plugins"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-31"
version: "Skin Studio documentation at main"
commit: "9605797be6443c2e1e0361b989f60c848cc4dcfb"
verification_ref: "https://github.com/open-mpc/mpc-vst-plugins/blob/9605797be6443c2e1e0361b989f60c848cc4dcfb/docs/SKIN_STUDIO.md"
license: "MIT (core); third-party terms vary"
license_status: "mixed"
license_notes: "Root LICENSE is MIT; embedded fonts SIL OFL and third-party files retain their own licences. Stock MPC artwork is not cleared for redistribution. Reference UI patterns; check asset rights before use."
reuse: "C"
devices: ["mpc-one-g2"]
topics: ["devices","akai","mpc","ui","touchscreen","design-system","typography","q-links"]
monitor: [{"id":"github:open-mpc/mpc-vst-plugins","name":"GitHub: Open MPC Skin Studio","kind":"github","repo":"open-mpc/mpc-vst-plugins","files":["README.md","LICENSE","docs/SKIN_STUDIO.md","docs/SKIN_3D.md","docs/COMMUNITY_SKINS.md"],"order":29}]
software: [{"group":"akai","order":66,"name":"Open MPC Skin Studio","role_ru":"редактор нативных экранных скинов, SVG и Q-Links","role_en":"native screen skin editor, SVG and Q-Links","platform_ru":"MPC touchscreen / desktop design editor","platform_en":"MPC touchscreen / desktop design editor","reuse":"C","preview":{"status":"pending","source_url":"https://github.com/open-mpc/mpc-vst-plugins/blob/main/docs/SKIN_STUDIO.md","image_url":null,"alt_ru":"Тизер Skin Studio требует отдельной проверки","alt_en":"Skin Studio teaser requires verification","rights":"No image copied; stock MPC assets are not cleared for redistribution."}}]
---
# Open MPC — Skin Studio

## UI-референс

Skin Studio объединяет параметрическую разметку, браузерный редактор, SVG/Inkscape и превью нативных экранных скинов MPC. Результат — layout, TUI.json, привязки Q-Links и графические состояния. В редакторе доступны страницы, слои, условные режимы, сетка, инспектор, темы, наборы контролов и проверки пересечений.

Важное ограничение: собственный шрифт и статические надписи могут быть запечены в графике; динамический текст значений рисует MPC собственными шрифтами. Размеры, метки и активные состояния следует проверять на экране, а не только на макете.

## Связь

- [UI-паттерны MPC](../../../docs/ui/mpc-touchscreen-patterns.md)
- [Skin Studio](https://github.com/open-mpc/mpc-vst-plugins/blob/9605797be6443c2e1e0361b989f60c848cc4dcfb/docs/SKIN_STUDIO.md)
- [Каталог экранов](https://open-mpc.github.io/)

Только UI-исследование по документации. Программы и устройства не тестировались, чужие графические материалы не копировались.
