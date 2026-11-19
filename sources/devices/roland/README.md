# roland: технические источники

[RU](README.md) | [EN](README.en.md)

[Официальные инструкции](../../../docs/devices/sp-404mkii/README.md)

- [klangfeld-labs/doom-os](klangfeld-labs--doom-os.md) — Ключевой custom firmware / OS layer на stock 5.52: sequencer, piano roll, instruments, parameter locks и automation.
- [tracelistener/SP-ETC](tracelistener--sp-etc.md) — Repository v9.53: Sound Generator, 13 kits, guitar synth и MIDI; базируется на DOOM OS 0.6.1.
- [SP-ETC documentation/patcher](tracelistener--sp-etc-site.md) — пользовательская инструкция, MIDI/controls, установка и rollback.
- [danielmcc123/doom-os-midi-conductor](danielmcc123--doom-os-midi-conductor.md) — Отдельная DOOM OS-based прошивка для DIN MIDI sequencing и CC/MIDI FX.
- [Freakier Firmware / Side-Piece](freakier-firmware--side-piece.md) — Proprietary browser-patched OS layer: multi-bus FX, LFO, ducker и Euclidean lanes.
- [littletools404/404busdriver](littletools404--404busdriver.md) — Web MIDI-контроллер FX buses; MANUAL.md, MIDI Mode A/B. Совместимость: SP-404MKII явно указан.
- [pauldavisf/sp404-pattern-exporter](pauldavisf--sp404-pattern-exporter.md) — USB MULTIPAD export, структура проектов/банков, checkpoints и WAV export. Совместимость: SP-404MKII явно указан; аппаратный тест здесь не выполнялся.
- [moahbeatlab/404tui](moahbeatlab--404tui.md) — GPL Go CLI/TUI: USB/projects, simulator, generators, phone UI, R36S и replay; hardware checks частичны.
- [sp404community/SP-404MK2-shortcuts](sp404community--sp-404mk2-shortcuts.md) — Парсинг таблиц PDF, JSON, переводы и публикация; README_RU.md. Совместимость: SP-404MK2; версия PDF должна быть выбрана отдельно.
- [Mudb0y/tallfree](mudb0y--tallfree.md) — Screen reader, firmware hooks, engine build и QEMU checks. Совместимость: SP-404MKII; README привязан к system program 5.52.
- [iare-digital/open404](iare-digital--open404.md) — USB CDC-ACM/protocol toolkit, backup и formats; community reverse engineering, README заявляет firmware 5.51.
- [nickpetty/dm-404](nickpetty--dm-404.md) — QEMU-based исследовательская среда и VST3 link; System Program 5.52 пользователь предоставляет самостоятельно.
- [irpina/Sampson-Sample-Manager](irpina--sampson-sample-manager.md) — Менеджер сэмплов; профили файлов и форматов для SP-404MKII и MPC One. Совместимость: Профили по README, ограничения G2 не подтверждены.

Дата проверки: 2026-11-19. Все описания основаны на README авторов; код и оборудование не тестировались. Лицензии отдельно не проверены. Сведения о старых моделях не доказывают совместимость с текущей.
