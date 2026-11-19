# Исследовательские инструменты SP-404MKII

## Уровни доверия

| Источник | Что даёт | Статус |
| --- | --- | --- |
| Roland Reference Manual / MIDI chart | официальные MIDI-возможности | первичный источник |
| open404 | USB CDC-ACM, sample/project tooling, Kaitai schemas | community reverse engineering; заявлена проверка 5.51 |
| dm-404 | эмуляция firmware и инструментированная среда | исследовательская среда; свой firmware пользователь получает сам |
| 404tui | Go CLI/TUI, offline projects, browser/handheld UI, simulator и performance replay | GPL community tool; hardware checks частичны |
| DOOM OS / Tallfree | firmware-level исследования и альтернативные сценарии | экспериментальный software/firmware слой |

## Альтернативные firmware

[DOOM OS](../../../sources/devices/roland/klangfeld-labs--doom-os.md) — главный найденный OS layer; он патчит stock 5.52 и добавляет sequencer, mixer, instruments, parameter locks и automation. Отдельные проекты SP-ETC, MIDI Conductor и Side-Piece нельзя считать независимыми add-ons: они выпускают собственный patched APP1 и требуют выбора одного варианта. См. [сводку](alternative-firmware.md).

## 404tui

[404tui](../../../sources/devices/roland/moahbeatlab--404tui.md) добавляет project lab, sequencer/slicer/generators, MIDI, phone UI, R36S и audio+event replay поверх SparkyMK2. Ценны architecture docs, simulator/fixtures, `doctor` и negative evidence. Это не официальная спецификация и не наш device-verified результат. См. [выжимку](404tui.md).

## Как использовать

- MIDI-автоматизацию лучше строить на официальной таблице.
- Offline parsing начинать с read-only extractors и corpus.
- Reverse engineering USB — только с captures, фиксированной прошивкой и изолированным тестовым проектом.
- Firmware/patching не является частью обычного development workflow; сначала recovery plan и оригинальный system program.

## Что не переносить в основную документацию как факт

Не считать claims из README аппаратно подтверждёнными, не приписывать Roland поддержку неофициального API и не хранить чужую firmware. Лицензии каждого проекта и его зависимостей проверяются перед переносом кода.

См. [source cards](../../../sources/devices/roland/README.md).
