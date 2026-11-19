# angellinares/dn2_firmware_explore

- **URL:** https://github.com/angellinares/dn2_firmware_explore
- **Автор / организация:** Angelina Linares and contributors
- **Тип:** firmware research, rebuild toolchain and mods
- **Раздел и теги:** Elektron, Digitone II, DN1, ELE3, ColdFire V4e, SHARC+, SysEx, mods
- **Задача:** исследовать, безопасно модифицировать и проверять пользовательскую копию firmware.
- **Краткое содержание:** `dnfw` разбирает SysEx/ELE3/aPLib, пересобирает integrity fields, применяет guarded patches/mods, строит compatibility matrix и поддерживает emulator/hardware evidence.
- **Статус знаний:** первичная документация и код; неофициальный проект
- **Доступность:** публичный repository, проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитаны README, AGENTS, CONTRIBUTING, LICENSE, THIRD-PARTY и основные technical docs; код, browser patcher и hardware не запускались.
- **Версия / commit:** `0394bbd627e40c8beb6a39e2ff368dad81d9afc0`; current mods primarily target Digitone II OS 1.11
- **Лицензия / условия:** GNU AGPL-3.0-or-later; third-party notices включают MIT/GPL components
- **Язык / платформы / зависимости:** Python 3.11; optional Rust packer; Node для browser parity tests; external emulator/disassembler для отдельных gates
- **Устройство / прошивка / транспорт:** Digitone II, Digitone, Digitone Keys; SysEx/ELE3; device evidence зависит от конкретного mod
- **Связанные записи:** [техническая карта](../../../docs/devices/digitone-ii/firmware-development.md), [browser tools](angellinares--dn2-firmware-explore-site.md)

## Основная ценность

Это одновременно format research, build system, mod framework и verification methodology. Особо полезны expected-byte guards, generated compatibility matrix, browser/CLI byte parity, recovery-first flashing и явное разделение emulator, external report и hardware confirmation.

## Ограничения

Нельзя хранить или распространять Elektron firmware. Нельзя считать emulator result device verification. AGPL-код не переносится в закрытый продукт как permissive donor.

## Дополнение: отображение параметров (2026-11-19)

На той же закреплённой ревизии прочитан [modulation-display.md](https://github.com/angellinares/dn2_firmware_explore/blob/0394bbd627e40c8beb6a39e2ff368dad81d9afc0/docs/modulation-display.md). Автор классифицирует девять stock-типов виджетов по emulator sweep и отдельно описывает собственные modulation overlays для Waverider/modview. Изображения и устройство нами не проверены; точная stock OS/build серии захватов не установлена.

[Конспект, ограничения и план визуального атласа](../../../docs/devices/digitone-ii/display-grammar.md). Значение после модуляции в памяти движка не является измерением аудио; custom usbprobe не является stock MIDI API. Это дополнение существующей карточки, не новый независимо проверенный источник.

Дополнительно прочитан `docs/ui-glyph-frames.md` на той же ревизии: статический анализ OS 1.11 описывает сохранённые кадры многих morphing glyphs, но не всех графиков. Прямой перенос адресов на 1.12 не проверен. В официальном руководстве 1.12 отдельно визуально просмотрены AMP/FX, страницы 60–62; это не проверка upstream emulator sweep. Подробности и хеши — в связанном конспекте.
