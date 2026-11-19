# ElekLabs/digikit

- **URL:** https://github.com/ElekLabs/digikit
- **Автор:** Em D; прежний адрес m-dwyer/digikit перенаправляется сюда.
- **Тип / теги:** firmware emulator, module runtime, Elektron, DN2, DT2, ColdFire, SHARC.
- **Задача в базе:** изучение штатного дисплея Digitone II без установки custom firmware на устройство.
- **Дата и способ проверки:** 2026-11-19; GitHub API redirect, README, docs/DEVELOPMENT.md, LICENSE, NOTICE; официальный SYX скачан отдельно и хеширован.
- **Commit:** `937991708c92ffc958b46a248c4b25f6667af210`.
- **Статус:** Documented; дополнительно выполнен локальный stock DN2 1.12 UI-only запуск и 18 кадров (Measured in emulator).
- **Платформы / зависимости:** desktop/web workbench; по документации mise, uv/Python 3.12, Rust, pnpm; headless release build Rust 1.98.1 проверен на macOS arm64; полный workbench не собирался.
- **Совместимость:** документация заявляет DN2 OS 1.12 и DT2 1.17; также сохранены ранние версии. DN2 hardware testing автор README не заявляет.
- **Лицензия:** AGPL-3.0-or-later с дополнительными условиями NOTICE (attribution, origin, names); не permissive donor для закрытого DigiTool. Полный аудит транзитивных зависимостей и file headers не выполнен.
- **Данные:** firmware предоставляет пользователь; права Elektron не покрываются лицензией кода.
- **Мониторинг:** новая карточка, ещё не включена в прежний квартальный набор из 143 источников.

## Проверка входного образа

В [DEVELOPMENT.md](https://github.com/ElekLabs/digikit/blob/937991708c92ffc958b46a248c4b25f6667af210/docs/DEVELOPMENT.md) приведён SHA-256 DN2 1.12: `7e5b8a733d4ab1fdf7e5d22757f7d8eddaa3cbf71d0858874a791844c02ceb35`. Он совпал с SYX из официального архива Elektron, скачанного 2026-11-19. Это проверка входных данных, не runtime compatibility test.

## Что использовать

Stock-image emulator — возможный внешний исследовательский инструмент для кадров дисплея. UI-only режим документирован отдельно от DSP; по документации DSP ещё не realtime. Не смешивать emulator screenshot с hardware confirmation.

Custom runtime, modules, USB PEEK и remote screen требуют отдельного контекста; их наличие не означает штатный MIDI API или возможность получить экран от официального устройства. Firmware patch/flash workflow не входит в задачу DigiTool.

[Результаты сверки дисплея](../../../docs/devices/digitone-ii/display-grammar.md) · [Различие digiemu и digikit](../../../docs/devices/digitone-ii/emulation.md).

[Локальный эксперимент, 18 кадров](../../../docs/devices/digitone-ii/display-atlas-1.12.md). Это не аппаратная или аудиопроверка.
