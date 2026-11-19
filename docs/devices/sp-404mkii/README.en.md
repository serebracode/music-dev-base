# Roland SP-404MKII

[RU](README.md) | [EN](README.en.md)

The SP-404MKII technical section separates three layers: Roland's published MIDI interface, project/storage formats, and unofficial USB/firmware research. They must not be conflated.

## Knowledge map

- [MIDI and real-time control](midi.md) — modes A/B, channels, notes, CC, program change, and clock.
- [USB, projects and formats](usb-projects.md) — the boundary between official MIDI and research protocols.
- [Alternative firmware and OS layers](alternative-firmware.md) — DOOM OS forks, experiment boundaries and rollback.
- [SP-ETC v9.53 technical snapshot](sp-etc-v9-53.md) — Sound Generator, kits, guitar synth, MIDI, install boundaries and verification status.
- [404tui technical synthesis](404tui.md) — USB/project tooling, terminal/web/R36S, generators and performance replay.
- [Research tools and risk](research-tools.md) — GitHub projects, their evidence status, and safe handling.
- [Official documents](official.md).
- [Source register](../../../sources/devices/roland/README.en.md).

## Core rule

Roland's version-5 manual publishes a MIDI chart but marks System Exclusive unsupported. A desktop app or a reverse-engineered USB tool does not turn that USB protocol into an official SysEx API. Memory, firmware, and write experiments belong to an experimental, backup-first layer.

## Version boundary

As of 2026-11-19, the official MIDI chart found is dated 2025-07-01 and marked Version 5. Verify controls, effect numbers, and behaviour against the installed firmware rather than carrying values forward from v1–v4 manuals without qualification.
