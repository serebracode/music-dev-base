# music-dev-base

[Русский](README.md) | [English](README.en.md)

## Последнее обновление

**18 ноября 2026**

- добавлен [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md): BrickSampler, BrickLooper, BrickTape, BrickFX и BrickAmbientFX;
- GrainBrick обновлён до [Beta 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md);
- добавлены [матрица софта](docs/software-examples/README.md) и [карта лицензий и доноров](docs/software-examples/licensing-and-donors.md);
- уточнён аппаратный путь микрофона RG353V;
- квартальный мониторинг охватывает **86 внешних источников**.

## Платформы и интерфейсы

| Платформа | Материалы | Интерфейс / границы |
| --- | --- | --- |
| Windows, macOS, Linux | JUCE, iPlug2, VSTGUI, DSP и plugin APIs | desktop и plug-in UI |
| iOS / macOS | AudioKitUI, AudioKit Controls | touch и SwiftUI |
| Browser / Web Audio | audio/ui, webaudio-controls, WAM | web controls и browser audio lifecycle |
| [MPC Standalone](docs/devices/mpc-one-g2/README.md) | MPC OS, MIDI, проекты, VST2 SDK | touchscreen и Q-Links; G2 требует теста |
| [monome norns](docs/ui/norns-patterns.md) | Lua scripts, studies, UI library | encoders, keys, малый экран |
| [SP-404MKII](docs/devices/sp-404mkii/README.md) | MIDI, проекты, DOOM OS, SP-ETC | experimental firmware boundary |
| [Handheld Linux](docs/platforms/handheld-linux/README.md) | TrimUI Brick, RG353V, RG40XXV, R36S, KNULLI, ArkOS | ARM64, ALSA/SDL, physical controls |
| [Digitone II](docs/devices/digitone-ii/README.md) | документация, SysEx, tools, firmware research | зависит от версии firmware |
| [MOTU M2](docs/devices/motu-m2/README.md) | USB audio и измерения | не firmware-платформа |

[Интерфейсы музыкального ПО](docs/ui/README.md) · [Документация устройств](docs/devices/README.md)

## Софт: применение и лицензии

Приоритет — открытые проекты, пригодные как доноры. Полная проверка: [лицензии и пригодность доноров](docs/software-examples/licensing-and-donors.md).

| Класс | Проекты | Использование |
| --- | --- | --- |
| **A — permissive** | ECHOFIELD, Pocket Synth, LVGL, Dear ImGui, Nuklear, audio/ui, AudioKit Controls, iPlug2, VSTGUI | основной пул доноров; сохранить notices и проверить dependencies |
| **B — copyleft** | BrickWorld, TrackWerk | только для GPL-compatible продукта |
| **C — conditional** | JUCE modules | AGPLv3 или commercial licence; examples — ISC |
| **D — reference only** | GrainBrick | код закрыт; не копировать реализацию |

| Назначение | Примеры | Платформа |
| --- | --- | --- |
| Granular / sampler | GrainBrick 2.0, BrickSampler | TrimUI Brick / KNULLI; GrainBrick также RG40XXV |
| Loop station | BrickLooper | TrimUI Brick / KNULLI |
| Multitrack / tape | BrickTape | TrimUI Brick / KNULLI |
| Effects | BrickFX, BrickAmbientFX | TrimUI Brick / KNULLI, USB audio |
| Tracker / portable apps | ChooChooTracker, ECHOFIELD, TrackWerk, Pocket Synth | handheld Linux |
| Desktop plug-ins | JUCE, iPlug2, VSTGUI examples | Windows, macOS, Linux |
| Web Audio | audio/ui, webaudio-controls, WAM | browser |
| Standalone plug-ins | MPC Plugin Builder examples | MPC Standalone |
| Device scripts / OS layers | norns studies, DOOM OS, SP-ETC | norns, SP-404MKII |

[Полная матрица софта](docs/software-examples/README.md)

## Проверки и работа с базой

**Софт и документация проверяются квартально:** 17 февраля, мая, августа и ноября. Мониторинг отслеживает repositories, releases/tags, LICENSE, README, CHANGELOG, manuals, firmware/download pages и сайты проектов.

[Мониторинг обновлений](maintenance/README.md) · [Каталог источников](sources/README.md) · [Как добавлять материалы](CONTRIBUTING.md) · [Правила для агентов](AGENTS.md)

### Открытые проверки

| ID | Нужно проверить | Раздел |
| --- | --- | --- |
| MIC-RG353V-001 | WAV/quality test и persistence микрофона RG353V | [протокол](docs/platforms/handheld-linux/mic-validation.md) |
| MPC-G2-VST | Установка и нагрузка внешнего VST2 на MPC One G2 | [профиль](docs/devices/mpc-one-g2/plugin-development.md) |
| SOURCE-LICENSES | LICENSE/NOTICE перед переносом кода и assets | [правила](CONTRIBUTING.md) |

Статусы: **по документации** · **проверено локально** · **проверено на устройстве** · **open**.
