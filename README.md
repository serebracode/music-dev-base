# music-dev-base

[Русский](README.md) | [English](README.en.md)

## 0. Последнее обновление

**18 ноября 2026**

- добавлен и проверен [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md): BrickSampler, BrickLooper, BrickTape, BrickFX и BrickAmbientFX;
- GrainBrick актуализирован до [Beta 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md);
- создана единая [матрица музыкального софта по платформам](docs/software-examples/README.md) и [лицензионная карта доноров](docs/software-examples/licensing-and-donors.md);
- подтверждён аппаратный путь встроенного микрофона RG353V и сохранён отдельный протокол проверки;
- в квартальном мониторинге теперь **86 внешних источников**.

Этот блок обновляется после каждого содержательного изменения: дата показывает состояние базы, а список — что именно появилось или было пересмотрено.

## 1. База знаний: платформы и интерфейсы

Личная структурированная база знаний по разработке музыкального ПО: DSP, плагины, MIDI, интерфейсы, протоколы и программируемые устройства. Здесь хранятся собственные конспекты и проверяемые карточки источников — не зеркала чужого кода, firmware или документации.

| Платформа / среда | Что описано | Интерфейс и ограничения |
| --- | --- | --- |
| Desktop и plug-in hosts: Windows, macOS, Linux | JUCE, iPlug2, VSTGUI, DSP и plugin APIs | mouse/keyboard, системные окна, плотная визуализация, accessibility |
| Apple native: iOS и macOS | AudioKitUI, AudioKit Controls | touch, SwiftUI controls, native state/data flow |
| Browser / Web Audio | audio/ui, webaudio-controls, WAM API | browser lifecycle, permissions, accessible web controls |
| [MPC Standalone](docs/devices/mpc-one-g2/README.md) | MPC OS, проекты, MIDI, SDK внешних VST2-плагинов | touchscreen, pages, 16 Q-Links; G2 требует hardware test |
| [monome norns](docs/ui/norns-patterns.md) | studies, Lua scripts и UI library | encoders, keys, redraw loop, малый экран |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.md) | MIDI, проекты, DOOM OS, SP-ETC и другие OS layers | pads, fixed workflow, experimental firmware boundary |
| [Handheld Linux](docs/platforms/handheld-linux/README.md) | TrimUI Brick, RG353V, RG40XXV, R36S, KNULLI, ArkOS, ALSA/SDL | physical controls, 640×480/малые экраны, ARM64, audio routing |
| [Elektron Digitone II](docs/devices/digitone-ii/README.md) | документация, SysEx, инструменты и firmware research | аппаратные controls; поведение зависит от firmware |
| [MOTU M2](docs/devices/motu-m2/README.md) | USB audio и измерительный слой | не firmware-платформа |

Главный раздел по проектированию: [Интерфейсы музыкального ПО](docs/ui/README.md). Сначала выбирается среда взаимодействия и способ ввода, затем UI-стек и визуальная эстетика.

## 2. Софт по применению, платформе и лицензии

В первую очередь база выделяет **открытые проекты, пригодные как доноры**. Подробные условия и обязательства: [Лицензии и пригодность софта как донора](docs/software-examples/licensing-and-donors.md).

| Приоритет | Проекты | Что это значит |
| --- | --- | --- |
| A — permissive | ECHOFIELD, Pocket Synth, LVGL, Dear ImGui, Nuklear, audio/ui, AudioKit Controls, iPlug2, VSTGUI | основной пул доноров; обычно достаточно notices, но проверяются точный LICENSE, file headers и dependencies |
| B — copyleft | BrickWorld suite, TrackWerk | доноры только для GPL-compatible продукта с выполнением source-distribution obligations |
| C — conditional | JUCE modules | AGPLv3 либо commercial licence; JUCE examples отдельно имеют ISC |
| D — reference only | GrainBrick | собственный код закрыт: можно изучать продуктовые идеи, но не копировать реализацию |

Полная таблица по назначению, платформе и совместимости: [Примеры музыкального софта по платформам](docs/software-examples/README.md).

| Назначение | Примеры | Целевая платформа |
| --- | --- | --- |
| Granular synthesis и sampler | GrainBrick 2.0, BrickSampler | TrimUI Brick / KNULLI; GrainBrick также подтверждён на RG40XXV |
| Loop station | BrickLooper | TrimUI Brick / KNULLI |
| Multitrack / tape recorder | BrickTape | TrimUI Brick / KNULLI |
| Stereo и ambient effects | BrickFX, BrickAmbientFX | TrimUI Brick / KNULLI, USB audio input |
| Tracker и portable music apps | ChooChooTracker, ECHOFIELD, TrackWerk, Pocket Synth | handheld Linux; совместимость проверяется по модели и OS image |
| Desktop plug-ins и приложения | JUCE, iPlug2, VSTGUI examples | Windows, macOS, Linux и plugin hosts |
| Apple-native audio UI | AudioKitUI, AudioKit Controls | iOS / macOS |
| Web Audio | audio/ui, webaudio-controls, WAM | браузер |
| Standalone external plug-ins | MPC Plugin Builder examples | MPC Standalone; MPC One G2 пока требует теста |
| Device scripts / OS layers | norns studies, DOOM OS, SP-ETC | norns и SP-404MKII; experimental boundary |

Framework, SDK example, готовое приложение и экспериментальная firmware — разные статусы. Наличие исходников не доказывает работу на соседнем устройстве.

## 3. Проверки, источники и работа с базой

### Что проверяется квартально

**Софт и документация проверяются раз в квартал** — 17 февраля, мая, августа и ноября. [Автоматический мониторинг](maintenance/README.md) отслеживает:

- GitHub repositories: default-branch commit, latest release, latest tag и ключевые README/CHANGELOG/LICENSE;
- официальные manuals, support pages, firmware/download pages и PDF;
- сайты приложений и опубликованные версии, если релизы распространяются вне GitHub Releases.

Мониторинг сообщает об изменении, исчезновении или ошибке доступа, но не устанавливает софт, не запускает firmware и не обновляет знания автоматически. После сигнала нужна ручная сверка версии, лицензии, модели и совместимости.

### Реестр открытых проверок

| ID | Что отсутствует | Следующий шаг | Раздел |
| --- | --- | --- | --- |
| MIC-RG353V-001 | Независимый WAV/quality test и reboot persistence RG353V mic | Повторить report автора с raw WAV, OS build, ALSA route и логами | [протокол](docs/platforms/handheld-linux/mic-validation.md) |
| MPC-G2-VST | Результат установки и нагрузки внешнего VST2 на MPC One G2 | Собрать, просканировать и проверить на G2 | [профиль](docs/devices/mpc-one-g2/plugin-development.md) |
| SOURCE-LICENSES | Разрешение на перенос чужого кода, firmware и ассетов | Проверить конкретный LICENSE/NOTICE до импорта | [правила](CONTRIBUTING.md) |

### Быстрый переход

| Нужно сделать | Куда идти |
| --- | --- |
| Выбрать платформу или модель интерфейса | [Платформы выше](#1-база-знаний-платформы-и-интерфейсы) · [Интерфейсы](docs/ui/README.md) |
| Найти софт по назначению и платформе | [Матрица примеров](docs/software-examples/README.md) |
| Найти DSP, MIDI/SysEx, plugin API или конкретный источник | [Каталог источников](sources/README.md) |
| Работать с портативным ARM/Linux устройством | [Handheld Linux](docs/platforms/handheld-linux/README.md) |
| Работать с конкретным прибором | [Документация устройств](docs/devices/README.md) |
| Проверить обновления | [Квартальный мониторинг](maintenance/README.md) |
| Добавить новое исследование | [Инструкция](CONTRIBUTING.md) · [шаблон карточки](templates/source.md) |
| Узнать правила для агента | [AGENTS.md](AGENTS.md) |

### Карта источников

- [DSP](sources/dsp/README.md)
- [MIDI и SysEx](sources/midi-sysex/README.md)
- [Аудиофреймворки и API плагинов](sources/audio-frameworks/README.md)
- [Интерфейсы](sources/ui/README.md)
- [Handheld Linux](sources/platforms/handheld-linux/README.md)
- [Elektron](sources/devices/elektron/README.md)
- [Akai](sources/devices/akai/README.md)
- [Roland](sources/devices/roland/README.md)

### Как читать статусы

- **по документации** — утверждение есть в первичном источнике;
- **проверено локально** — воспроизведено вне целевого устройства;
- **проверено на устройстве** — записаны модель, OS/firmware, процедура и результат;
- **гипотеза / open** — вопрос не закрыт и не должен использоваться как факт.
