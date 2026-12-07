---
id: "source-platforms-handheld-linux-oakmoss-repo"
title: "oakMOSS"
url: "https://github.com/spruceUI/oakMOSS"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-21"
version: "v0.7.0-beta.1 (2026-11-04)"
commit: null
verification_ref: null
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "Project-owned scripts/configs/docs are CC BY-NC 4.0; other sources have GPL, LGPL, ISC and third-party terms; built Brick image contains vendor components including proprietary PowerVR and trimui_inputd. Commercial reuse is restricted."
reuse: "C"
devices: ["trimui-brick"]
topics: ["platforms","trimui-brick","handheld-linux","operating-system","sd-boot","emmc-research"]
monitor: [{"id":"github:spruceui/oakmoss","name":"GitHub: spruceUI/oakMOSS","kind":"github","repo":"spruceUI/oakMOSS","files":["README.md","LICENSE"],"order":164}]
software: [{"group":"handheld","order":103,"name":"oakMOSS","role_ru":"Минимальный Linux с ядром и драйверами для запуска spruceOS на Brick","role_en":"Minimal bootable Linux base with kernel and drivers for spruceOS on Brick","platform_ru":"TrimUI Brick / Allwinner A133P","platform_en":"TrimUI Brick / Allwinner A133P","reuse":"C","preview":{"status":"verified-external","source_url":"https://github.com/spruceUI/oakMOSS#readme","image_url":"https://raw.githubusercontent.com/spruceUI/oakMOSS/HEAD/assets/spruce-tree.png","width":88,"height":152,"alt_ru":"Контурный логотип oakMOSS","alt_en":"oakMOSS outline logo","rights":"External source preview only; not stored in this repository."}}]
---

# oakMOSS

## Проверенное по источнику

**oakMOSS v0.7.0-beta.1 (4 ноября 2026)** — отдельная **базовая Linux-система** для Allwinner A133P, в том числе **обычного TrimUI Brick**. Поверх неё запускается spruceOS 4.6.0 или более новая совместимая версия. Автор сообщает проверку образа Brick на **одной реальной консоли**; это beta, а не многоустройственный qualification test.

На Brick oakMOSS поставляется как **microSD образ** рядом с сохранённой заводской **eMMC**. По `docs/trimui.md` внутренняя eMMC видна как `mmcblk0`, TF-карта как `mmcblk1`. Карточный образ содержит собственные kernel/rootfs, но сохраняет byte-identical компоненты штатной цепочки загрузки TrimUI, а также пути recovery (`awimg` updater, USB efex, FEL). Настроен A/B выбор rootfs на карте; это **не означает**, что альтернативная ОС установлена во внутреннюю память.

## Установка в eMMC — основной исследовательский факт

В официальной документации пункт **“The eMMC install (a per-model awimg), only after the card works”** помещён в незавершённые задачи. Значит, **проверенного готового eMMC installer нет**. На текущем этапе oakMOSS можно рассматривать как reference для boot-chain, squashfs/rootfs, A/B и сборки будущего установщика, а не как готовую замену внутренней прошивки.

База собрана на vendor Tina Linux/kernel 4.9.191; есть закрытые компоненты PowerVR и `trimui_inputd`. Лицензия собственных файлов проекта — **CC BY-NC 4.0**, сторонних — по компонентам; коммерческий reuse требует правового анализа.

## Сверка

[README](https://github.com/spruceUI/oakMOSS) · [TrimUI A133P/eMMC boot](https://github.com/spruceUI/oakMOSS/blob/main/docs/trimui.md) · [status](https://github.com/spruceUI/oakMOSS/blob/main/docs/status.md) · [LICENSE](https://github.com/spruceUI/oakMOSS/blob/main/LICENSE). Статус — documented; аппаратную проверку выполнял автор на одном Brick, не мы.
