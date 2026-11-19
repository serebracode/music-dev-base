# complex-ping/overtone

- **URL:** https://github.com/complex-ping/overtone
- **Автор / организация:** complex-ping
- **Тип:** custom firmware and verified patcher
- **Раздел и теги:** Digitone II, OS 1.12, machines, inserts, modulation, sequencing
- **Задача:** собрать Overtone из пользовательской копии stock OS 1.12 и документировать новые musical/UI systems.
- **Краткое содержание:** SOPHIE, MACHINEDRUM, LOOP, THRU, per-track inserts, followers, dual arps, MIDI modulation, GROOVE, slides и DSP-load UI.
- **Статус знаний:** первичный README, release metadata, pack manifest и source
- **Доступность:** публичный repository, проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитаны README, LICENSE, pack index/manifest, releases и builder source; код и hardware не запускались.
- **Версия / tag / commit:** release 1.6 (2026-11-16), commit `8e56e1b1db1f32a8a69d4a8055e0d57ea4296035`
- **Лицензия / условия:** AGPL-3.0-or-later; credits/ports проверять отдельно; firmware Elektron не распространяется
- **Язык / платформы / зависимости:** browser builder либо Python 3.11 patcher; Elektron Transfer для установки
- **Устройство / прошивка / транспорт:** только Digitone II OS 1.12; USB normal install, DIN MIDI recovery
- **Связанные записи:** [техническая карта Overtone](../../../docs/devices/digitone-ii/overtone.md), [builder](complex-ping--overtone-site.md)

## Evidence

Pack 1.6 фиксирует stock и output SHA-256. Upstream заявляет emulator suites на real MAIN OS и SHARC DSP. README отдельно подтверждает full device checks для 1.4; exact 1.6 нельзя автоматически считать столь же hardware-verified.

## Ограничения

Overbridge не знает новых names/ranges; stock project round-trip не проверен; GROOVE заменяет swing; heavy machines и inserts могут перегрузить DSP.
