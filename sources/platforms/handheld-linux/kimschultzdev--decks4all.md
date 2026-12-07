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
devices: ["r36-ultra", "r36s"]
topics: ["handheld-linux", "dj", "sdl2", "waveform", "audio-engine", "midi", "ui"]
monitor: [{"id":"github:kimschultzdev/decks4all","name":"GitHub: kimschultzdev/decks4all","kind":"github","repo":"kimschultzdev/decks4all","files":["README.md","LICENSE","THIRD_PARTY.md","docs/ARCHITECTURE.md","docs/CHANGELOG.md"],"order":190}]
software: [{"group":"handheld","order":110,"name":"decks4all","role_ru":"двухдековый DJ-плеер с beat grid, waveform, MIDI и эффектами","role_en":"two-deck DJ player with beat grids, waveforms, MIDI and effects","summary_ru":"DJ-плеер на C11/SDL2 для Linux-handheld и desktop: две деки, трёхполосные waveform, beat grid, MIDI learn и раздельный headphone cue. Пример аудиодвижка и UI для малого экрана.","summary_en":"C11/SDL2 DJ player for Linux handhelds and desktop: two decks, three-band waveforms, beat grids, MIDI learn and separate headphone cue. A small-screen UI and audio-engine reference.","platform_ru":"R36 Ultra / ROCKNIX / PortMaster; Windows, macOS, Linux","platform_en":"R36 Ultra / ROCKNIX / PortMaster; Windows, macOS, Linux","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/kimschultzdev/decks4all#readme","image_url":"https://raw.githubusercontent.com/kimschultzdev/decks4all/HEAD/platform/icons/decks4all-1024.png","width":1024,"height":1024,"alt_ru":"Значок decks4all с двумя вертушками","alt_en":"decks4all icon with two turntables","rights":"External source preview only; not stored in this repository."}}]
---
# decks4all

Двухдековый DJ-плеер на C11 и SDL2. Автор указывает R36 Ultra с ROCKNIX и экраном 720×720 как опорную конфигурацию, а также desktop-сборки и пакет PortMaster. В README автора устройство названо Anbernic R36 Ultra, но производитель не подтверждён.

**R36S — перспективная платформа для проверки**, а не подтверждённая цель: классические R36S и R36 Ultra — разные устройства, обычно с SoC RK3326, при этом у R36S экран 4:3, у Ultra — 1:1. Автор предусматривает масштабирование на другие экраны; PortMaster поддерживает R36S на некоторых прошивках. Это повышает вероятность совместимости, но не подтверждает запуск decks4all на R36S. Проверить конкретную ревизию, прошивку и PortMaster, отображение, кнопки, SDL/audio backend, MIDI и маршрутизацию звука. Совместимость с RG353V и TrimUI Brick также не подтверждена. Приложение и оборудование нами не запускались.

Справка: [поддерживаемые устройства PortMaster](https://portmaster.games/installation/supported-handhelds/), [сведения о R36 Ultra](https://www.handhelds.wiki/R36_Ultra), [сравнение R36S и R36 Ultra](https://r36s-console.com/en-intl/products/r36-ultra).

## Что изучать

- `src/analysis.c` — BPM, сетка и полосы waveform; `src/track.c` — декодирование на loader thread и кэш анализа. README описывает синхронизацию через PLL и key lock на WSOLA с NEON для ARM.
- `src/engine.c` — аудиоколбэк, дек, EQ, эффекты, headphone cue и output routing. Архитектура проекта предписывает не выполнять блокировки, выделение памяти и файловый ввод-вывод в audio callback. Это заявление проекта, а не проведённый аудит.
- `src/ui.c` и `main.c` — компоновка под 720×720 и другие пропорции, трёхполосные waveform, overview, кэш текстур и ограничение частоты кадров. Скины меняют цвета, а не layout.
- `src/mapping.c` и `src/plat.c` — два слоя кнопок и MIDI learn; raw MIDI на Linux, WinMM и CoreMIDI на других платформах. Headphone cue: stereo, split, четырёхканальный интерфейс или два устройства.
- `docs/ARCHITECTURE.md` описывает потоки и offline test mode с dummy video, scripted input, WAV и скриншотами. Это пример тестового подхода, не свидетельство наших испытаний.

Первичные материалы: [README](https://github.com/kimschultzdev/decks4all/blob/2a78312e17a620b8460773d210b49431c5ef3b36/README.md), [архитектура](https://github.com/kimschultzdev/decks4all/blob/2a78312e17a620b8460773d210b49431c5ef3b36/docs/ARCHITECTURE.md), [сторонние компоненты](https://github.com/kimschultzdev/decks4all/blob/2a78312e17a620b8460773d210b49431c5ef3b36/THIRD_PARTY.md).
