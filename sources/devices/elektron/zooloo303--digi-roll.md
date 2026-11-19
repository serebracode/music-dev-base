# zooloo303/digi-roll

- **URL:** https://github.com/zooloo303/digi-roll
- **Автор / организация:** zooloo303 / contributors
- **Тип:** репозиторий и техническая документация
- **Раздел и теги:** Digitone II, SysEx, pattern format, Web MIDI
- **Задача:** Разбирать и записывать DN2 pattern-kit dumps с явными evidence grades.
- **Краткое содержание:** Browser piano roll содержит подробные документы по Elektron SysEx framing и формату Digitone II pattern dump. Автор помечает поля как hardware-observed, sibling inference или controlled experiment и отказывает неизвестным struct versions.
- **Статус знаний:** по документации
- **Доступность:** доступен
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** Проверены repository metadata и документы docs/dn2-pattern-format.md и docs/elektron-sysex-protocol.md; код не запускался, устройство не тестировалось.
- **Версия / tag / commit:** commit aa22cede04b89b01286f3118542273c34c182993
- **Лицензия / условия:** LICENSE не обнаружен GitHub; reference only, код и fixtures не копировать без разрешения
- **Язык / платформы / зависимости:** JavaScript, browser, Web MIDI
- **Устройство / прошивка / транспорт:** Digitone II OS 1.10D build 0049; SysEx; авторские hardware captures
- **Связанные записи:** [SYXGRID](xrcstrecords--syxgrid-digitone-ii.md), [Digitone II](../../../docs/devices/digitone-ii/README.md)

## Полезные детали

Особенно ценны provenance grades, refusal on unknown struct version, round-trip tests и разделение DN2/DT2 parameter IDs. Это исследовательские данные конкретного build, не универсальная спецификация Elektron.

## Ограничения и следующий шаг

Перед записью на другой OS build получить собственный dump, diff и round-trip. Репозиторий без лицензии не является донором кода.
