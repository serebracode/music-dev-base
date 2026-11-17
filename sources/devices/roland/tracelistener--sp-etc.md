# tracelistener/SP-ETC

- **URL:** https://github.com/tracelistener/SP-ETC
- **Документация / patcher:** https://tracelistener.github.io/SP-ETC/
- **Автор / организация:** tracelistener.
- **Тип:** custom firmware fork / browser patcher для SP-404MKII.
- **Раздел и теги:** devices/roland; SP-404MKII, DOOM OS, synth, kits, guitar synth, MIDI, effects.
- **Статус знаний:** первичный README автора; проект экспериментальный и не Roland-supported.
- **Дата и способ проверки:** 2026-11-17; прочитаны README.md (blob `db73f822a1a6b0a851d7d2dc39547ade87b74898`) и опубликованная документация/patcher. Код и hardware не запускались.
- **Версия / база:** Sound Generator + Kits v9.53 (2026-11-12); включает DOOM OS 0.6.1 ED5E и принимает только чистый Roland 5.52 APP1.
- **Совместимость:** установка заменяет текущий stock/DOOM OS/older mod; переход с более нового DOOM OS может не перенести новые settings/patterns.
- **Лицензия:** собственные условия и third-party notices — читать LICENSE/THIRD-PARTY-NOTICES до повторного использования.
- **Риск:** hidden FX в прежних builds могли резко повысить громкость; README требует понижать мониторинг и сохранять known-good firmware pair.

## Два носителя одного проекта

Репозиторий — технический источник (код, README, LICENSE), а GitHub Pages — пользовательская инструкция и browser patcher. Это одна карточка проекта, но мониторинг проверяет оба URL: документация может измениться отдельно от default-branch README.

## Полезное

Four-voice Sound Generator, 13 synthesized kits, guitar synth, arpeggiator, per-pad envelope, bounce-in-place, note repeat, scales, extra FX pages и MIDI. Автор приводит emulator tests и частичные hardware test claims, но exact v9.53 не был hardware-tested по README.

## Связь

- [Альтернативные firmware](../../../docs/devices/sp-404mkii/alternative-firmware.md)
- [индекс Roland](README.md)
