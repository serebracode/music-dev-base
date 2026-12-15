---
id: "source-devices-m-vave-aarongrando-jamesos"
title: "aarongrando/JamesOS"
url: "https://github.com/aarongrando/JamesOS"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-15"
version: "JamesOS 1.0.1, Build 3597 (2026-12-08)"
commit: null
verification_ref: "README, release notes, build instructions, LICENSE and third-party notices reviewed; release v1.0.1"
license: "GPL-3.0-only"
license_status: "verified"
license_notes: "Firmware is GPL-3.0-only. Plaits/Braids/stmlib files retain their own MIT notices; m-bootloader is MIT; fonts and other third-party components have separate notices. Preserve notices and satisfy GPL source/distribution requirements."
reuse: "C"
devices: ["m-vave-fm-1","m-vave-smk-37"]
topics: ["devices","firmware","groovebox","synthesizer","drum-machine","sequencer","midi","mpe","plaits","accessibility","ui"]
monitor: [{"id":"github:aarongrando/JamesOS","name":"GitHub: aarongrando/JamesOS","kind":"github","repo":"aarongrando/JamesOS","files":["README.md","CHANGELOG.md","LICENSE","docs/BUILD.md","docs/legal/THIRD-PARTY-NOTICES.md"],"order":500},{"id":"github:aarongrando/jamesos-plaits","name":"GitHub: aarongrando/jamesos-plaits","kind":"github","repo":"aarongrando/jamesos-plaits","files":["README.md","LICENSE"],"order":501},{"id":"github:aarongrando/jamesos-cli","name":"GitHub: aarongrando/jamesos-cli","kind":"github","repo":"aarongrando/jamesos-cli","files":["README.md","LICENSE"],"order":502}]
software: [{"order":300,"group":"firmware","order":17,"name":"JamesOS / JamesOS-K","role_ru":"открытая прошивка groovebox: синтезаторы, драм-машина, sequencer и song arranger","role_en":"open groovebox firmware: synths, drum kit, sequencer and song arranger","summary_ru":"GPL-3.0-only прошивка для M-VAVE FM-1 и семейства SMK-37: 24 Plaits engines, полифония, chords, MPE, LFO, эффекты, MIDI-протокол JCP, экранные кривые и screen-reader. Полезна как открытый донор firmware/audio/UI-архитектуры при соблюдении copyleft и notices.","summary_en":"GPL-3.0-only firmware for M-VAVE FM-1 and SMK-37 family: 24 Plaits engines, polyphony, chords, MPE, LFOs, effects, JCP MIDI protocol, display curves and screen-reader support. A useful open firmware/audio/UI reference and donor subject to copyleft and notices.","platform_ru":"M-VAVE FM-1; SMK-37 Pro и совместимые SMK-37; USB MIDI; browser editor","platform_en":"M-VAVE FM-1; SMK-37 Pro and compatible SMK-37; USB MIDI; browser editor","reuse":"C","preview":{"status":"verified-external","source_url":"https://github.com/aarongrando/JamesOS#screens","image_url":"https://raw.githubusercontent.com/aarongrando/JamesOS/main/docs/images/1.0/fm1-block.png","alt_ru":"Экран arranger BLOCK в JamesOS на FM-1","alt_en":"JamesOS FM-1 arranger BLOCK screen","rights":"External source preview only; not stored in this repository.","order":503}}]
---

# aarongrando/JamesOS

## Что это

Открытая community-прошивка, превращающая **M-VAVE FM-1** в groovebox; **JamesOS-K** переносит тот же workflow на клавишные семейства **SMK-37**, включая M-VAVE SMK-37 Pro. Проверенная версия: **1.0.1, Build 3597 от 8 декабря 2026**.

## Музыкальная и техническая часть

- 24 движка Mutable Instruments Plaits, 128 стартовых звуков, три polyphonic synth tracks и четырёхголосая drum kit на Plaits percussion.
- До четырёх нот на step, MPE, chord mode, patterns до 64 steps, conditions, arpeggiator, drum retrigger и song arranger до 64 blocks.
- Track filters/envelopes/glide/low-pass gate, два modulation patch slots на track, tempo-synced track/global LFO, shared delay/reverb, drive и punch effects.
- 12 project slots; браузерный Editor для backup/restore; JCP open control protocol и jamesos-cli для чтения и изменения song во время playback скриптом или AI assistant.
- HD display с control graphics, filter/envelope curves и screen-reader over USB MIDI.
- Build from source: open pi32v2 LLVM compiler, pinned AC79 SDK, Plaits submodule, host regression tests и comparison fixtures.

## Польза для нашей базы

JamesOS — один из наиболее полезных открытых примеров связки **firmware + polyphonic synthesis + sequencer + device-native UI + MIDI automation**. Его стоит изучать для:

- архитектуры музыкальной прошивки на ограниченном MCU;
- интеграции Plaits и copyleft audio components;
- модели паттернов, song blocks, modulation и live performance;
- JCP/MIDI control surface и программного управления через CLI;
- экранной визуализации кривых фильтра/envelope и accessibility;
- сравнения FM-1 и SMK-37 layout при общей source tree.

Связанные проекты: [JamesOS Plaits](https://github.com/aarongrando/jamesos-plaits), [jamesos-cli](https://github.com/aarongrando/jamesos-cli), [FM-1 Screen Reader](https://charlesvestal.github.io/fm1-reader/), [JCP](https://gjelly.com/JamesOS/manual).

## Установка и риски

Перед обновлением сохранить проекты: установка на FM-1 с M-VAVE V16 очищает все 12 project slots. Не прерывать USB-обновление; interruption может оставить инструмент неработоспособным. JamesOS не открывает Felucca projects/sounds. Для разработки использовать pinned build instructions и тестовый экземпляр устройства; не переносить прошивку на несовместимую ревизию.

## Лицензионная граница

Основная прошивка — GPL-3.0-only, поэтому производные распространяемые работы должны соблюдать GPL и требования по corresponding source. MIT-компоненты и шрифты имеют отдельные notices. Перед использованием как донора сверять docs/legal/THIRD-PARTY-NOTICES.md, file headers, SDK terms и условия конкретной аппаратной ревизии.

## Мониторинг

Проверять ежеквартально: releases/tags, README, docs/BUILD.md, release notes, LICENSE, third-party notices, JamesOS Plaits, jamesos-cli, installer/manual links и совместимость FM-1/SMK-37.
