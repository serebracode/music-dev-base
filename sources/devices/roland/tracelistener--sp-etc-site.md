# SP-ETC documentation and browser patcher

- **URL:** https://tracelistener.github.io/SP-ETC/
- **Автор / организация:** tracelistener
- **Тип:** опубликованная документация / browser firmware patcher
- **Раздел и теги:** SP-404MKII, Sound Generator, kits, guitar synth, MIDI, effects
- **Задача:** зафиксировать пользовательский интерфейс, install/rollback procedure и текущие возможности SP-ETC.
- **Краткое содержание:** Страница описывает Sound Generator + Kits v9.53, DOOM OS 0.6.1 ED5E, 13 kits, 32-sound guitar synth, MIDI in/out, pad tools и hidden FX.
- **Статус знаний:** первичная документация автора; не Roland-supported
- **Доступность:** публичный сайт, проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитана опубликованная страница и сравнена с README/CHANGELOG upstream; patcher не запускался, firmware не загружалась.
- **Версия / база:** Sound Generator + Kits v9.53; stock Roland 5.52 APP1; DOOM OS 0.6.1 build ED5E
- **Лицензия / условия:** собственный upstream MIT; DOOM OS и DM-404 attribution сохранены в repository notices; firmware Roland не распространять.
- **Устройство / прошивка / транспорт:** Roland SP-404MKII; patched APP1 + original APP0; MIDI DIN/USB behaviour требует device test.
- **Связанные записи:** [repository](tracelistener--sp-etc.md), [технический срез v9.53](../../../docs/devices/sp-404mkii/sp-etc-v9-53.md)

## Важные границы

Patcher работает локально в browser и принимает только чистый firmware 5.52 APP1. Это не автоматическая flash utility. Точный combined build v9.53 upstream не помечает hardware-verified.

## Риск

Делать backup и держать громкость низкой. Hidden effect parameters могут создавать опасный gain/feedback; две известные особенно опасные настройки удалены, но общий риск остаётся.
