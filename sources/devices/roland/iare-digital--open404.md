# iare-digital/open404

- **URL:** https://github.com/iare-digital/open404
- **Автор / организация:** iare-digital
- **Тип:** открытый Go toolkit, CLI и библиотека; MIT по README.
- **Раздел и теги:** devices/roland; SP-404MKII, USB CDC-ACM, project, sample, MIDI, reverse engineering.
- **Задача:** программное управление, backup/export и исследование протокола SP-404MKII.
- **Статус знаний:** community reverse engineering; не официальный Roland API.
- **Дата и способ проверки:** 2026-11-17; прочитан README.md, blob `527435c977150c0872cd6…`; код и железо не запускались.
- **Версия / firmware:** авторы заявляют тестирование на SP-404MKII firmware 5.51; это не доказывает совместимость с 5.50/5.52 или будущими версиями.
- **Лицензия / условия:** MIT по README; перед переносом частей кода сверить LICENSE и зависимости.
- **Риски:** README прямо предупреждает о flash/internal memory, data loss, project corruption и необходимости backup.

## Полезное

README описывает USB CDC-ACM protocol, Kaitai schemas, PCAP-based tests, WAV I/O, project backup/restore и MIDI constants. Это сильный источник гипотез, corpus и read-only tooling; write operations требуют отдельного аппаратного теста.

## Связь

- [SP-404MKII USB, проекты и форматы](../../../docs/devices/sp-404mkii/usb-projects.md)
- [индекс Roland](README.md)
