# Digitone II Mods browser tools

- **URL:** https://angellinares.github.io/dn2_firmware_explore/
- **Автор / организация:** angellinares/dn2_firmware_explore
- **Тип:** static browser patcher and design tools
- **Раздел и теги:** Digitone II, browser firmware tooling, Mod Composer, glyph editor
- **Задача:** создавать guarded modified images локально в browser и визуализировать firmware UI assets.
- **Краткое содержание:** Mod Composer, Firmware Check, LFO Shape Bench, Glyph Editor, Glyph Animator и страницы отдельных mods.
- **Статус знаний:** source-backed; сайт не открылся через текущий web reader
- **Доступность:** GitHub Pages URL; source `site/index.html` проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитан source сайта на upstream commit; browser UI и file processing не запускались.
- **Версия / commit:** repository commit `0394bbd627e40c8beb6a39e2ff368dad81d9afc0`
- **Лицензия / условия:** AGPL-3.0-or-later; пользователь самостоятельно предоставляет Elektron OS image
- **Устройство / прошивка / транспорт:** Digitone II OS 1.11; сайт создаёт файл, но не отправляет его на устройство
- **Связанные записи:** [repository](angellinares--dn2-firmware-explore.md), [техническая карта](../../../docs/devices/digitone-ii/firmware-development.md)

## Безопасная архитектура

Обработка выполняется локально, output проверяется до download, incompatibilities отражаются в Mod Composer. Flashing намеренно отделён и остаётся решением владельца устройства.

## UI-ценность

Это пример интерфейса инженерного музыкального инструмента: общая модель сборки для CLI/browser, явные версии и conflicts, device-shaped glyph tools и отсутствие скрытого автоматического flashing.
