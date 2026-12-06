---
id: "source-platforms-handheld-linux-kimschultzdev-decks4all"
title: "decks4all"
url: "https://github.com/kimschultzdev/decks4all"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-06"
version: "1.0"
commit: "2a78312e17a620b8460773d210b49431c5ef3b36"
license: "GPL-3.0-or-later"
license_status: "verified"
license_notes: "GPL-3.0-or-later applies to the project; third-party libraries and the Barlow Condensed font have separate notices in THIRD_PARTY.md. Check obligations for any reused component."
reuse: "B"
devices: ["r36-ultra"]
topics: ["handheld-linux", "dj", "sdl2", "waveform", "audio-engine", "midi", "ui"]
monitor: [{"id":"github:kimschultzdev/decks4all","name":"GitHub: kimschultzdev/decks4all","kind":"github","repo":"kimschultzdev/decks4all","files":["README.md","LICENSE","THIRD_PARTY.md","docs/ARCHITECTURE.md","docs/CHANGELOG.md"],"order":190}]
software: [{"group":"handheld","order":110,"name":"decks4all","role_ru":"двухдековый DJ-плеер с beat grid, waveform, MIDI и эффектами","role_en":"two-deck DJ player with beat grids, waveforms, MIDI and effects","summary_ru":"DJ-плеер на C11/SDL2 для Linux-handheld и desktop: две деки, трёхполосные waveform, beat grid, MIDI learn и раздельный headphone cue. Пример аудиодвижка и UI для малого экрана.","summary_en":"C11/SDL2 DJ player for Linux handhelds and desktop: two decks, three-band waveforms, beat grids, MIDI learn and separate headphone cue. A small-screen UI and audio-engine reference.","platform_ru":"R36 Ultra / ROCKNIX / PortMaster; Windows, macOS, Linux","platform_en":"R36 Ultra / ROCKNIX / PortMaster; Windows, macOS, Linux","reuse":"B"}]
---
# decks4all

Двухдековый DJ-плеер на C11 и SDL2. Автор указывает экран 720×720 и Anbernic R36 Ultra с ROCKNIX как опорную конфигурацию, а также desktop-сборки и пакет PortMaster. Совместимость с RG353V, R36S и TrimUI Brick не подтверждена: проверить архитектуру, ОС, SDL/audio backend, разрешение, входы и маршрутизацию на конкретном устройстве. Приложение и оборудование нами не запускались.

## Что изучать

- `src/analysis.c` — BPM, сетка и полосы waveform; `src/track.c` — декодирование на loader thread и кэш анализа. README описывает синхронизацию через PLL и key lock на WSOLA с NEON для ARM.
- `src/engine.c` — аудиоколбэк, дек, EQ, эффекты, headphone cue и output routing. Архитектура проекта предписывает не выполнять блокировки, выделение памяти и файловый ввод-вывод в audio callback. Это заявление проекта, а не проведённый аудит.
- `src/ui.c` и `main.c` — компоновка под 720×720 и другие пропорции, трёхполосные waveform, overview, кэш текстур и ограничение частоты кадров. Скины меняют цвета, а не layout.
- `src/mapping.c` и `src/plat.c` — два слоя кнопок и MIDI learn; raw MIDI на Linux, WinMM и CoreMIDI на других платформах. Headphone cue: stereo, split, четырёхканальный интерфейс или два устройства.
- `docs/ARCHITECTURE.md` описывает потоки и offline test mode с dummy video, scripted input, WAV и скриншотами. Это пример тестового подхода, не свидетельство наших испытаний.

Первичные материалы: [README](https://github.com/kimschultzdev/decks4all/blob/2a78312e17a620b8460773d210b49431c5ef3b36/README.md), [архитектура](https://github.com/kimschultzdev/decks4all/blob/2a78312e17a620b8460773d210b49431c5ef3b36/docs/ARCHITECTURE.md), [сторонние компоненты](https://github.com/kimschultzdev/decks4all/blob/2a78312e17a620b8460773d210b49431c5ef3b36/THIRD_PARTY.md).
