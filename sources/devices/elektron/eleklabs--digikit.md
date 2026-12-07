---
id: "source-devices-elektron-eleklabs-digikit"
title: "ElekLabs/digikit"
url: "https://github.com/ElekLabs/digikit"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "937991708c92ffc958b46a248c4b25f6667af210."
commit: "937991708c92ffc958b46a248c4b25f6667af210"
license: "LicenseRef-Proprietary"
license_status: "custom"
license_notes: "AGPL-3.0-or-later с дополнительными условиями NOTICE (attribution, origin, names); не permissive donor для закрытого DigiTool. Полный аудит транзитивных зависимостей и file headers не выполнен."
reuse: "?"
devices: ["digitone-ii"]
topics: ["devices","firmware-emulator","module-runtime","elektron","dn2","dt2","coldfire","sharc"]
monitor: []
software: [{"group":"elektron","order":32,"name":"ElekLabs/digikit","role_ru":"stock firmware emulator/UI capture","role_en":"stock firmware emulator/UI capture","platform_ru":"Digitone II OS 1.12","platform_en":"Digitone II OS 1.12","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/ElekLabs/digikit#readme","image_url":"https://raw.githubusercontent.com/ElekLabs/digikit/HEAD/docs/images/workbench-emulator-thumb.png","width":720,"height":450,"alt_ru":"Окно эмулятора digikit с Digitone II","alt_en":"digikit emulator window with a Digitone II","rights":"External source preview only; not stored in this repository."}}]
---
# ElekLabs/digikit

## Проверка входного образа

В [DEVELOPMENT.md](https://github.com/ElekLabs/digikit/blob/937991708c92ffc958b46a248c4b25f6667af210/docs/DEVELOPMENT.md) приведён SHA-256 DN2 1.12: `7e5b8a733d4ab1fdf7e5d22757f7d8eddaa3cbf71d0858874a791844c02ceb35`. Он совпал с SYX из официального архива Elektron, скачанного 2026-11-19. Это проверка входных данных, не runtime compatibility test.

## Что использовать

Stock-image emulator — возможный внешний исследовательский инструмент для кадров дисплея. UI-only режим документирован отдельно от DSP; по документации DSP ещё не realtime. Не смешивать emulator screenshot с hardware confirmation.

Custom runtime, modules, USB PEEK и remote screen требуют отдельного контекста; их наличие не означает штатный MIDI API или возможность получить экран от официального устройства. Firmware patch/flash workflow не входит в задачу DigiTool.

[Результаты сверки дисплея](../../../docs/devices/digitone-ii/display-grammar.md) · [Различие digiemu и digikit](../../../docs/devices/digitone-ii/emulation.md).

[Локальный эксперимент, 18 кадров](../../../docs/devices/digitone-ii/display-atlas-1.12.md). Это не аппаратная или аудиопроверка.
