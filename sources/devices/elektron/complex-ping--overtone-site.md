# Overtone Builder

- **URL:** https://complex-ping.github.io/overtone/
- **Автор / организация:** complex-ping/overtone
- **Тип:** static browser firmware builder
- **Раздел и теги:** Digitone II, browser patcher, verified output, local processing
- **Задача:** собрать Overtone 1.6 локально из официального OS 1.12 ZIP.
- **Краткое содержание:** пошаговый builder проверяет input, применяет pack, rebuild/sign и разрешает download только при exact output hash.
- **Статус знаний:** source-backed; UI не запускался
- **Доступность:** GitHub Pages; source `index.html` проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитаны HTML/worker/pack manifest в repository; firmware не загружалась.
- **Версия / commit:** Overtone 1.6, repository commit `8e56e1b1db1f32a8a69d4a8055e0d57ea4296035`
- **Лицензия / условия:** AGPL-3.0-or-later; пользователь предоставляет stock firmware
- **Устройство / прошивка / транспорт:** Digitone II OS 1.12; builder не flash устройство
- **Связанные записи:** [repository](complex-ping--overtone.md), [техническая карта](../../../docs/devices/digitone-ii/overtone.md)

## UI-паттерн

Хороший пример safe firmware UI: numbered steps, explicit stock-version gate, local-only processing, visible verification и download только проверенного artifact.
