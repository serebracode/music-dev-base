# Примеры музыкального софта по платформам

[RU](README.md) | [EN](README.en.md)

Этот раздел отвечает на практический вопрос: **какие музыкальные приложения, плагины, скрипты и экспериментальные системные слои уже существуют для разных runtime-платформ и чему у них можно научиться**. Это не рейтинг и не утверждение совместимости с соседним устройством.

Главный фильтр для повторного использования кода: [лицензии и пригодность проектов как доноров](licensing-and-donors.md). Сначала рассматриваются permissive проекты, затем copyleft/conditional; закрытые проекты остаются reference-only.

## Матрица

| Платформа / runtime | Примеры в базе | Тип | Что изучать | Граница |
| --- | --- | --- | --- | --- |
| Windows, macOS, Linux; plugin hosts | [JUCE](../../sources/ui/juce-framework--juce.md), [iPlug2](../../sources/ui/iplug2--iplug2.md), [VSTGUI](../../sources/ui/steinbergmedia--vstgui.md) | frameworks, UI toolkit и examples | устройство проекта, DSP/UI separation, plug-in formats, host integration | наличие example не равно готовому продукту или поддержке всех форматов |
| iOS / macOS native | [AudioKitUI](../../sources/ui/audiokit--audiokit-ui.md), [AudioKit Controls](../../sources/ui/audiokit--controls.md) | SwiftUI controls и visualisation components | touch, accessibility, native state/data flow | это компоненты, не универсальный desktop/firmware UI |
| Browser / Web Audio | [audio/ui](../../sources/ui/cutoff--audio-ui.md), [webaudio-controls](../../sources/ui/g200kg--webaudio-controls.md), [WAM API](../../sources/ui/webaudiomodules--api.md) | controls, components и module API | accessible parameters, Web Components, browser plug-in model | browser timing, permissions и audio lifecycle отличаются от native |
| Firmware emulation | [digiemu](../devices/digitone-ii/emulation.md) | emulator, headless checker и reverse-engineering tools | firmware CI, timing, audio/MIDI/storage gates, evidence labels | проверенные цели — mk1/Models; Digitone II не подтверждён |
| MPC Sample | [Rhythmer OS](../devices/mpc-sample/README.md), [Melodee](../../sources/devices/akai/keremimo--melodee-sample.md), [SampQOL OS](../../sources/devices/akai/snarebes--sampqol-os.md), [MiniMod](../../sources/devices/akai/ioma8--mpc-minimod.md) | grooveboxes, SD-card mods и research tooling | plug-in hosting, sampling/looper, hardware UI, project safety, format/device probes | точная firmware; разные лицензии B/D/A; физические тесты не выполнены |
| MPC Standalone | [MPC Plugin Builder SDK](../devices/mpc-one-g2/plugin-development.md) | внешние instrument/effect examples и packaging | ARM DSP, parameter/state model, JSON UI, Q-Links | MPC One G2 ещё требует отдельного hardware test |
| monome norns | [studies и UI library](../ui/norns-patterns.md) | Lua scripts и device-native UI patterns | encoders, keys, redraw loop, малый экран | norns patterns полезны как reference, но не переносятся один к одному |
| Roland SP-404MKII | [DOOM OS, SP-ETC](../devices/sp-404mkii/alternative-firmware.md) и [404tui](../devices/sp-404mkii/404tui.md) | OS layers, USB/project tools и UI | reverse engineering, offline model, generators и replay | community layer; firmware pin, backup и проверка write paths |
| Handheld Linux / KNULLI / ArkOS | [BrickWorld, GrainBrick 2.0, R36S tools и 404tui/sp404h](../platforms/handheld-linux/r36s-open-music.md) | beta apps, ports и open instruments | SDL/ALSA, core/platform split, controls, 640×480 и deploy | модель, image, ABI и input/audio/USB проверяются отдельно |

## Как пользоваться примерами

1. Сначала выбрать **целевую платформу и способ ввода**, затем пример.
2. Отделить готовое приложение от framework, SDK example и firmware experiment.
3. Переносить архитектурный приём, а не неподтверждённое обещание совместимости.
4. Перед копированием кода или ассетов проверить конкретный LICENSE/NOTICE; карточка источника не даёт разрешение автоматически.
5. Для hardware-цели записать модель, OS/firmware, architecture, build, audio route и результат теста.

## BrickWorld

[BrickWorld](../../sources/platforms/handheld-linux/brickworld--github.md) — отдельный GPL-3.0 suite для Original TrimUI Brick + KNULLI, а не продолжение GrainBrick. На 18 ноября 2026 опубликованы BrickSampler 2.0.0, BrickLooper 1.5.0, BrickTape 1.1.0, BrickFX 1.0.0 и BrickAmbientFX 1.0.0; BrickCompanion пока только анонсирован.

Это особенно полезный набор implementation examples: Python/Pygame/NumPy отвечают за UI и control layer, native C/ALSA engines — за real-time audio. В исходниках есть USB clock-drift correction, MIDI, built-in mic/USB capture, projects/state и desktop test paths. Заявленные latency и hardware results пока имеют статус «по документации».

## GrainBrick 2.0

На 18 ноября 2026 актуальный опубликованный релиз — [GrainBrick Beta 2.0, tag v2.0.0-beta.2](../../sources/platforms/handheld-linux/grainbrick--2.0-release.md), опубликованный 17 ноября. По описанию релиза добавлены LIVE MODE, RHYTHM, расширенный ORBIX, два wavetable-осциллятора, global tempo, MIDI Learn/Clock/transport и экспериментальный BLE MIDI.

Точно заявленные tested devices для этой beta: Original TrimUI Brick и Anbernic RG40XXV, оба с KNULLI. Другие handheld могут работать, но для exact Beta 2.0 не валидированы. Само приложение бесплатно для скачивания, однако его собственный код сейчас не open source.

## 404tui

[404tui](../devices/sp-404mkii/404tui.md) — GPL Go application и reference: одно core для terminal/browser/R36S, simulator/offline model и audio+event replay. Код — только для GPL-compatible reuse; patterns можно реализовать независимо.

## R36S open instruments

[RHYTHM](../../sources/platforms/handheld-linux/r36s--rhythm.md), ECHOFIELD и два Pocket Synth расширяют handheld-примеры реальным исходным кодом для маленького Linux-устройства. Их ценность — не в обещании «работает на любом R36S», а в конкретных донорских приёмах: разделение core/platform, desktop/headless tests, SDL2/ALSA diagnostics, cross-build и device-specific MIDI bridge. Полная карта и границы доказательств — в [разделе R36S](../platforms/handheld-linux/r36s-open-music.md).

## Обновления

GitHub-репозитории из матрицы входят в [квартальный мониторинг](../../maintenance/README.md). Для GrainBrick монитор сравнивает default-branch commit, latest release, latest tag и ключевые файлы; новая версия создаёт сигнал для ручной сверки карточки и этой матрицы. Мониторинг не устанавливает релиз и не доказывает совместимость.

