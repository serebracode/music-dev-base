# Roland SP-404MKII

[RU](README.md) | [EN](README.en.md)

Технический раздел по SP-404MKII строится вокруг трёх разных слоёв: опубликованный Roland MIDI-интерфейс, формат/хранилище проектов и неофициальные USB/firmware-исследования. Их нельзя смешивать.

## Карта знаний

- [MIDI и управление в реальном времени](midi.md) — режимы A/B, каналы, notes, CC, program change и clock.
- [USB, проекты и форматы](usb-projects.md) — граница между официальным MIDI и исследовательскими протоколами.
- [Альтернативные firmware и OS layers](alternative-firmware.md) — DOOM OS, forks, experiment boundaries и rollback.
- [SP-ETC v9.53](sp-etc-v9-53.md) — Sound Generator, kits, guitar synth, MIDI, install boundaries и verification status.
- [404tui](404tui.md) — USB/project tooling, terminal/web/R36S, генераторы и performance replay.
- [Исследовательские инструменты и риск](research-tools.md) — полезные проекты GitHub с доказательным статусом и правилами безопасной работы.
- [Официальные документы](official.md).
- [Реестр исходников](../../../sources/devices/roland/README.md).

## Главный принцип

Руководство Roland для firmware/manual version 5 публикует MIDI chart, но помечает System Exclusive как не поддерживаемый. Наличие desktop app либо reverse-engineered USB-инструмента не превращает USB-протокол в официальный SysEx API. Любое исследование памяти, firmware или записи в устройство — экспериментальный слой с backup first.

## Версионная граница

На 2026-11-19 найден официальный MIDI chart с датой 2025-07-01 и Version 5. Поля, номера effects и поведение надо сверять с установленной прошивкой, а не переносить из старых v1–v4 manual без пометки.
