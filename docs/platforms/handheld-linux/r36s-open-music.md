# Открытое музыкальное ПО для R36S

Срез на 20 ноября 2026. Эти проекты — источники архитектурных решений и кода с разными условиями; ни одна сборка в этой базе не запускалась.

| Проект | Что изучать | Лицензия / граница |
| --- | --- | --- |
| [RHYTHM](../../../sources/platforms/handheld-linux/r36s--rhythm.md) | C11 drum machine, separated core/host, render и тесты | GPL-3.0-or-later; USB MIDI на R36S не подтверждён, sampling — внутренний mix |
| [ECHOFIELD](../../../sources/platforms/handheld-linux/echofield--readme.md) | granular DSP, diagnostics, ABI и performance budget | MIT по root LICENSE; в описанной версии нет USB recording |
| [Pocket Synth](../../../sources/platforms/handheld-linux/pocket-synth--readme.md) | C++17/SDL2, looper и cross-build | MIT; baseline/sysroot и конкретный image важны |
| [PocketSynth](../../../sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md) | Godot 3.5, USB MIDI bridge | MIT; author report для одного контроллера/устройства |
| [404tui / sp404h](../../devices/sp-404mkii/alternative-firmware.md) | Go core, offline model и R36S-facing UI | см. карточку проекта; не расширять compatibility claim |

## Выводы для новой разработки

- Переносить подход — separation core/platform, headless tests, diagnostics и event replay — прежде неподтверждённого устройства/firmware claim.
- Проверять LICENSE и third-party assets отдельно. Доступность исходников не равна разрешению копировать весь проект.
- USB MIDI/capture и latency проверять на своём board/OS/device; разные опубликованные примеры доказывают только свои тракты.
