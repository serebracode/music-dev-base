# digitone-2-modding-skill

- **URL:** https://github.com/complex-ping/digitone-2-modding-skill/blob/bf003cf2a5b8f51d4bb8030f77fba9a02931a810/skills/digitone-2-modding-skill/SKILL.md
- **Автор / организация:** complex-ping
- **Тип:** устанавливаемый AI-agent skill
- **Раздел и теги:** Digitone II, firmware, ColdFire, SHARC, emulators, flashing
- **Задача:** вести агента через создание DN2 firmware mods на пользовательской копии OS 1.11.
- **Краткое содержание:** workspace setup, firmware atlases, ColdFire C hooks, SHARC DSP blocks, static hardware rules, two emulators, tests, build/sign и controlled flashing.
- **Статус знаний:** первичный SKILL.md и references
- **Доступность:** stable permalink, проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитаны SKILL, setup/workflow/firmware/SHARC/emulator references, LICENSE и THIRD-PARTY; skill не устанавливался и команды не запускались.
- **Версия / commit:** repository commit `bf003cf2a5b8f51d4bb8030f77fba9a02931a810`
- **Лицензия / условия:** основной repository MIT; digikit-derived files GPL-2.0, см. THIRD-PARTY; firmware Elektron не включена
- **Язык / платформы / зависимости:** Python 3.11+, dnfw, m68k GCC, digikit; optional PyPy/cffi/MIDI packages
- **Устройство / прошивка / транспорт:** Digitone II OS 1.11 baseline; recovery DIN MIDI; USB flashing требует отдельного разрешения владельца
- **Связанные записи:** [skills catalogue](README.md), [Overtone](../../docs/devices/digitone-ii/overtone.md), [dnfw research](../../docs/devices/digitone-ii/firmware-development.md)

## Полезные правила

Spec first; failing emulator test before fix; stock control in the same run; emulator plus static checks before flash; one named image with checksum; stop and restate evidence after two failed flashes; distinguish voices from tracks; never read uninitialised DDR; keep stock recovery image.

## Безопасное применение

Skill сам содержит flashing commands, но наша база не разрешает агенту самостоятельно flash устройство. Setup может clone/install dependencies только после отдельного согласования. Skill целится в OS 1.11, тогда как Overtone 1.6 — OS 1.12; нельзя переносить addresses/hooks без port audit.
