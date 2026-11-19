# tracelistener/SP-ETC

- **URL:** https://github.com/tracelistener/SP-ETC
- **Автор / организация:** tracelistener
- **Тип:** custom firmware fork / исходники browser patcher
- **Раздел и теги:** devices/roland; SP-404MKII, DOOM OS, synth, kits, guitar synth, MIDI, effects
- **Статус знаний:** первичные README, CHANGELOG, LICENSE и technical notes; проект экспериментальный и не Roland-supported.
- **Дата и способ проверки:** 2026-11-19; прочитаны repository head, README.md, CHANGELOG.md, LICENSE и THIRD-PARTY-NOTICES.md. Код и hardware не запускались.
- **Версия / commit:** Sound Generator + Kits v9.53; commit `95aa2cb3d388ccf627c6276120a025a98c256307`; включает DOOM OS 0.6.1 ED5E и принимает только чистый Roland 5.52 APP1.
- **Совместимость:** установка заменяет текущий stock/DOOM OS/older mod; переход с более нового DOOM OS может не перенести новые settings/patterns.
- **Лицензия:** repository MIT; DOOM OS copyright сохранён. FX deep-edit table получен из MIT-licensed DM-404 и указан в THIRD-PARTY-NOTICES.
- **Риск:** hidden FX могут резко повышать level; исходную firmware pair и backups хранить отдельно.

## Проверенный статус

Нового релиза после v9.53 не найдено. Последний upstream commit датирован 2026-11-12. README и CHANGELOG подтверждают четыре voices, 13 kits, guitar synth, MIDI in/out, pad tools, hidden FX и bundled DOOM OS 0.6.1. Exact combined build v9.53 в changelog обозначен как ещё не hardware-verified.

## Связь

- [опубликованный patcher и документация](tracelistener--sp-etc-site.md)
- [технический срез v9.53](../../../docs/devices/sp-404mkii/sp-etc-v9-53.md)
- [альтернативные firmware](../../../docs/devices/sp-404mkii/alternative-firmware.md)
