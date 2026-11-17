# Исследовательские инструменты SP-404MKII

## Уровни доверия

| Источник | Что даёт | Статус |
| --- | --- | --- |
| Roland Reference Manual / MIDI chart | официальные MIDI-возможности | первичный источник |
| open404 | USB CDC-ACM, sample/project tooling, Kaitai schemas | community reverse engineering; заявлена проверка 5.51 |
| dm-404 | эмуляция firmware и инструментированная среда | исследовательская среда; свой firmware пользователь получает сам |
| DOOM OS / Tallfree | firmware-level исследования и альтернативные сценарии | экспериментальный software/firmware слой |

## Как использовать

- MIDI-автоматизацию лучше строить на официальной таблице.
- Offline parsing начинать с read-only extractors и corpus.
- Reverse engineering USB — только с captures, фиксированной прошивкой и изолированным тестовым проектом.
- Firmware/patching не является частью обычного development workflow; сначала recovery plan и оригинальный system program.

## Что не переносить в основную документацию как факт

Не считать claims из README аппаратно подтверждёнными, не приписывать Roland поддержку неофициального API и не хранить чужую firmware. Лицензии каждого проекта и его зависимостей проверяются перед переносом кода.

См. [source cards](../../../sources/devices/roland/README.md).
