---
id: "source-devices-elektron-angellinares-dn2-firmware-explore"
title: "angellinares/dn2_firmware_explore"
url: "https://github.com/angellinares/dn2_firmware_explore"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "0394bbd627e40c8beb6a39e2ff368dad81d9afc0; current mods primarily target Digitone II OS 1.11"
commit: "0394bbd627e40c8beb6a39e2ff368dad81d9afc0"
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "GNU AGPL-3.0-or-later; third-party notices включают MIT/GPL components"
reuse: "B"
devices: ["digitone-ii"]
topics: ["devices","elektron","digitone-ii","dn1","ele3","coldfire-v4e","sharc","sysex","mods"]
monitor: []
software: [{"group":"elektron","order":24,"name":"dn2_firmware_explore / dnfw","role_ru":"firmware toolchain/patcher","role_en":"firmware toolchain/patcher","platform_ru":"Digitone II OS 1.11+","platform_en":"Digitone II OS 1.11+","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/angellinares/dn2_firmware_explore#readme","image_url":"https://raw.githubusercontent.com/angellinares/dn2_firmware_explore/HEAD/docs/img/mod-logo-concept.png","width":1024,"height":512,"alt_ru":"Пиксельная иллюстрация проекта dnfw","alt_en":"dnfw project pixel-art illustration","rights":"External source preview only; not stored in this repository."}}]
---
# angellinares/dn2_firmware_explore

## Основная ценность

Это одновременно format research, build system, mod framework и verification methodology. Особо полезны expected-byte guards, generated compatibility matrix, browser/CLI byte parity, recovery-first flashing и явное разделение emulator, external report и hardware confirmation.

## Ограничения

Нельзя хранить или распространять Elektron firmware. Нельзя считать emulator result device verification. AGPL-код не переносится в закрытый продукт как permissive donor.

## Дополнение: отображение параметров (2026-11-19)

На той же закреплённой ревизии прочитан [modulation-display.md](https://github.com/angellinares/dn2_firmware_explore/blob/0394bbd627e40c8beb6a39e2ff368dad81d9afc0/docs/modulation-display.md). Автор классифицирует девять stock-типов виджетов по emulator sweep и отдельно описывает собственные modulation overlays для Waverider/modview. Изображения и устройство нами не проверены; точная stock OS/build серии захватов не установлена.

[Конспект, ограничения и план визуального атласа](../../../docs/devices/digitone-ii/display-grammar.md). Значение после модуляции в памяти движка не является измерением аудио; custom usbprobe не является stock MIDI API. Это дополнение существующей карточки, не новый независимо проверенный источник.

Дополнительно прочитан `docs/ui-glyph-frames.md` на той же ревизии: статический анализ OS 1.11 описывает сохранённые кадры многих morphing glyphs, но не всех графиков. Прямой перенос адресов на 1.12 не проверен. В официальном руководстве 1.12 отдельно визуально просмотрены AMP/FX, страницы 60–62; это не проверка upstream emulator sweep. Подробности и хеши — в связанном конспекте.
