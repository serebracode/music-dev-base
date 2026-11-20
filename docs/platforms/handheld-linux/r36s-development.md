# R36S — Linux, toolchains и доставка приложений

Не смешивать ABI, ядра и DTB разных образов. Выбранный путь всегда фиксируется как `модель × плата × панель × image × kernel × libc × SDL × ALSA × input map`.

## Карта системных путей

| Среда | Для чего полезна | Граница |
| --- | --- | --- |
| [ArkOS-R3XS](../../../sources/platforms/handheld-linux/r36s--arkos-archive.md) | исторический ориентир panel/boot-решений | архивирован; не активная рекомендация |
| [dArkOSRE-R36](../../../sources/platforms/handheld-linux/r36s--darkosre.md) | подбор образа по плате и панели | статус поддержки различается по ревизиям |
| [ArkOS4Clone](../../../sources/platforms/handheld-linux/r36s--arkos4clone.md) | DTB-анализ и настройка клонов | не доказательство поддержки всех клонов |
| [Arch R](../../../sources/platforms/handheld-linux/r36s--arch-r.md) | современный userspace, pacman и build tooling | real-time audio и периферия требуют своих тестов |

## Практические reference-пути

- [Programming the R36S](../../../sources/platforms/handheld-linux/r36s--programming.md): C/C++, SDL2, ALSA, SSH и native-menu integration; не запускать команды из примера без сверки с образoм.
- FrostMiKu Pocket Synth: macOS desktop build, SDL2/CMake, Zig/sysroot и PortMaster — полезный маршрут cross-build, но зависимый от libc baseline.
- [RHYTHM](../../../sources/platforms/handheld-linux/r36s--rhythm.md): отделяет core от host, содержит headless/audio tests и ARM64 packaging; код GPL.
- ECHOFIELD: интересен диагностикой и ABI-подходом. В описанном состоянии USB recording не работает, поэтому не считать его рабочим capture-path.
- [PocketSynth Harmonic Systems](../../../sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md): документированный rawmidi→UDP мост для Godot 3.5, а не универсальный MIDI-рецепт.

## Архитектура приложения

1. `core`: DSP и event model без знания консоли.
2. `platform-r36s`: SDL input map, ALSA choice, scale, paths и deploy.
3. Отдельные target-слои для Brick/RG353V; не ссылать один firmware profile на другое железо.
4. Audio callback не делает файловые операции, UI, сеть и тяжёлое логирование; буферы предвыделены, xruns измеряются.
5. Проекты хранятся вне директории бинарника и используют atomic save/recovery.
