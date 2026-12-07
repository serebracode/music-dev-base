---
id: "source-platforms-handheld-linux-brickworld-github"
title: "BrickWorld GitHub repository"
url: "https://github.com/brickworldhub/brickworldhub.github.io"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "default branch main; на момент проверки head d1dc370f5f4f43bac48bd5a407ad76b2e296698e; GitHub Releases отсутствуют, версии публикуются как ZIPs и исходники в репозитории/на сайте."
commit: "d1dc370f5f4f43bac48bd5a407ad76b2e296698e"
license: "LicenseRef-Custom"
license_status: "custom"
license_notes: "repository license GPL-3.0; отдельные app README указывают GPL-3.0 или GPL-3.0-or-later. Bundled NumPy и fonts сохраняют собственные лицензии; проверять конкретный каталог/ZIP перед переиспользованием."
reuse: "B"
devices: ["trimui-brick"]
topics: ["platforms","trimui-brick","knulli","python","pygame","numpy","c","alsa","midi","gpl-3-0"]
monitor: [{"id":"github:brickworldhub/brickworldhub.github.io","name":"GitHub: brickworldhub/brickworldhub.github.io","kind":"github","repo":"brickworldhub/brickworldhub.github.io","files":["README.md","src/README.md","LICENSE","src/bricksampler/CHANGELOG.md","src/brickambientfx/CHANGELOG.md"],"order":84}]
software: [{"group":"handheld","order":78,"name":"BrickWorld suite","role_ru":"BrickSampler, BrickLooper, BrickTape, BrickFX, BrickAmbientFX","role_en":"BrickSampler, BrickLooper, BrickTape, BrickFX, BrickAmbientFX","platform_ru":"TrimUI Brick / KNULLI","platform_en":"TrimUI Brick / KNULLI","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/brickworldhub/brickworldhub.github.io#readme","image_url":"https://raw.githubusercontent.com/brickworldhub/brickworldhub.github.io/HEAD/trimui-brick-colours.jpg","width":1200,"height":900,"alt_ru":"Три handheld TrimUI Brick разных цветов","alt_en":"Three TrimUI Brick handhelds in different colours","rights":"External source preview only; not stored in this repository."}}]
---
# BrickWorld GitHub repository

## Что особенно полезно для разработки

- явное разделение UI/control process и real-time C audio thread;
- ALSA capture/output и clock-drift correction между USB device и codec;
- физическая навигация, MIDI Learn/Clock, project/state files;
- desktop test path для части приложений;
- пять разных продуктовых форм вокруг одного hardware/runtime слоя.

## Ограничения и следующий шаг

Это молодой проект, а не доказательство долговременной стабильности. Заявления о latency, no-dropout и hardware behavior принадлежат авторской документации; для нашей базы они остаются «по документации» до воспроизводимого теста. Не переносить compatibility на RG353V, RG40XXV или другую ОС без отдельной проверки.
