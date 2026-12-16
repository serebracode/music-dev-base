# Источники: portable Linux music platforms

[RU](README.md) | [EN](README.en.md)

Первичные источники для [платформы handheld Linux](../../../docs/platforms/handheld-linux/README.md). Одна карточка соответствует одному URL; одинаковый проект может иметь несколько карточек для кода, руководства, issue и лицензии.

## Hardware, kernel и ОС

- TrimUI Brick: [Device Tree](trimui--shauninman-device-tree.md), [hardware testing](trimui--hardware-testing.md), [per-LED research](nextui--brick-per-led-research.md), [Altstrument music index](altstrument--trimui-brick.md)

- [Anbernic RG353V/RG353VS](anbernic--rg353v-rg353vs.md), [PCB report](reddit--rg353v-pcb-mic.md), [Nuxnik teardown](nuxnik--rg353v-disassembly.md), [iFixit speaker](ifixit--rg353v-speaker.md), [iFixit board](ifixit--rg353v-board.md), [Linux patch](linux-rockchip--rg353v-vs-patch.md)
- [Linux RG353V DTS](linux--rg353v-dts.md), [RG353x DTSI](linux--rg353x-dtsi.md), [RK817 codec](linux--rk817-codec.md), [ALSA PCM](linux--alsa-pcm.md)
- [dArkOS build](darkos--build-rg353v.md), [DTS](darkos-kernel--rg353v-dts.md), [codec](darkos-kernel--rk817-codec.md), [state](darkos--asound-state-rk3566.md), [install](darkos--finishing-touches-rk3566.md), [asoundrc](darkos--rg353v-asoundrc.md)
- [TurboRelic state](turborelic--asound-state.md), [routing](turborelic--asound-conf.md)
- [ROCKNIX](rocknix--rg353.md), [ArkOS](arkos--repo.md), [ArkOS wiki](arkos--wiki.md)
- [KNULLI devices](knulli--supported-devices.md), [TrimUI Brick](knulli--trimui-brick.md), [Android audio input](android--audio-input.md)

## Apps и device reports

- [Jammr — Pocket Jam Station](benwager--jammr.md)
- [RHYTHM](r36s--rhythm.md), [PocketSynth (Harmonic Systems)](r36s--pocketsynth-harmonicsystems.md), [R36S programming guide](r36s--programming.md)
- [ChooChooTracker manual](choochootracker--manual.md), [SDL capture](choochootracker--sdl-capture.md), [Brick Pro issue](choochootracker--brick-pro-issue.md), [license](choochootracker--license.md)
- [BrickWorld site](brickworld--site.md), [GitHub/source](brickworld--github.md)
- [GrainBrick README](grainbrick--readme.md), [Beta 2.0 release](grainbrick--2.0-release.md), [USB-audio issue](grainbrick--usb-audio-issue.md)
- [ECHOFIELD](echofield--readme.md), [license](echofield--license.md)
- [TrackWerk](trackwerk--readme.md), [Pocket Synth](pocket-synth--readme.md)
- [TrimUI Brick Resources](trimui--resources.md), [Nerves RG40XX V](nerves--rg40xxv.md)
- [Android report](reddit--rg353v-android-mic.md), [mic mention](reddit--rg353v-mic-mention.md), [ChooChooTracker hardware report](reddit--choochootracker-mic-test.md)

## TrimUI: SDK, приложения и архитектура

- [Handkit](handkit--repo.md), [EUCLIDTRACK](euclidtrack--repo.md), [PolyBrik](polybrik--repo.md), [M8Tape](m8tape--repo.md)
- [TortOS Installer](tortos--installer.md), [TortOS/Buildroot report](reddit--tortos-cold-boot.md), [cross-compilation discussion](reddit--brick-cross-compilation.md)
- [TortOS OS](tortos--repo.md), [plastron/Buildroot](plastron--repo.md), [ChaOS](chaos--repo.md), [spruceOS](spruceos--repo.md), [oakMOSS](oakmoss--repo.md) — отдельные системные источники, без дублирования существующего TortOS Installer или мониторинга spruceOS
- [Music Application Development thread](reddit--music-app-development-linux-boxes.md), [OZMA](reddit--ozma-groovebox.md), [RetroHub](reddit--retrohub-brick.md), [Rust UI](reddit--brick-rust-ui.md)
- [GrainBrick FAQ](reddit--grainbrick-faq-2026-11.md), [TruePOD USB DAC report](reddit--truepod-brick-pro-usb-dac.md), [Brick Pro USB-C failure report](reddit--brick-pro-usb-c-audio.md)

## TrimUI: известные отказы и измерения

- [NextUI #891: MIDI-only device as DAC](nextui--issue-891-midi-as-dac.md)
- [Brick Pro firmware #4: Wi-Fi freezes/reboots](brickpro--firmware-issue-4.md)
- [spruceOS #1616: idle speaker noise](spruceos--issue-1616-audio-noise.md)
- [trimui-fixes: explicit USB DAC routing](trimui-fixes--usb-dac.md)
- [MinUI-Zero playback-latency decisions](minui-zero--audio-latency.md)

## RG353V: системная разработка

- [TurboRelic Yocto developer report](reddit--turborelic-yocto.md)

## R36S: ОС, платы и USB

- [Arch R](r36s--arch-r.md), [archived ArkOS-R3XS](r36s--arkos-archive.md), [ArkOS4Clone](r36s--arkos4clone.md), [dArkOSRE-R36](r36s--darkosre.md)
- [clone reference](r36s--clones-wiki.md), [OTG community report](r36s--otg-reddit.md), [USB-gadget fixtures](r36s--usb-gadget-fixtures.md)

## UI

- [audio/ui](audio-ui--repo.md)
- [norns UI library](norns--ui.md)

Все устойчивые external sources добавлены в квартальный мониторинг. Для GrainBrick достаточно одной repository-записи: она отслеживает latest release/tag и ключевые файлы; immutable-карточка конкретного релиза не требует отдельного дублирующего monitor target. Мониторинг не доказывает работу приложения, аудиоввода или совместимость.
