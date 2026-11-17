# danielmcc123/doom-os-midi-conductor

- **URL:** https://github.com/danielmcc123/doom-os-midi-conductor
- **Автор / организация:** danielmcc123.
- **Тип:** modified firmware / DOOM OS distribution для управления внешними synths через DIN MIDI.
- **Раздел и теги:** devices/roland; SP-404MKII, DOOM OS, MIDI, CC, sequencer, routing.
- **Статус знаний:** первичный README автора; экспериментальный проект, не Roland API.
- **Дата и способ проверки:** 2026-11-17; прочитан README.md, blob `ecf56d2eb8e396f9bfb3934ab72cae02c5351cf2`; код и hardware не запускались.
- **Версия / база:** актуальная README описывает DOOM OS 0.7.4 build 651C на Roland 5.52; patcher принимает только original 5.52 APP1.
- **Проверка автора:** tested on one unit only; меняет Roland routines.
- **Лицензия:** PolyForm Shield 1.0.0 для собственных частей; DOOM OS используется с permission, условия версий различаются.
- **Риск:** firmware может brick device; хранить оригинальные файлы для rollback.

## Полезное

Преобразует SP в MIDI sequencer: tracks отправляют notes, piano roll, 36 CC dials, recorded CC moves, MIDI FX, device definitions и project-level routing. Особенно полезен для изучения UX контроля внешних устройств с pad-based interface.

## Связь

- [Альтернативные firmware](../../../docs/devices/sp-404mkii/alternative-firmware.md)
- [индекс Roland](README.md)
