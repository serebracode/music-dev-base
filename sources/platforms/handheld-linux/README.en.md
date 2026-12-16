# Sources: portable Linux music platforms

[RU](README.md) | [EN](README.en.md)

Primary sources for the [handheld Linux platform](../../../docs/platforms/handheld-linux/README.en.md). One card corresponds to one URL; a single project may have separate cards for code, documentation, issues and licence.

## Hardware, kernel and OS

- TrimUI Brick: [Device Tree](trimui--shauninman-device-tree.md), [hardware testing](trimui--hardware-testing.md), [per-LED research](nextui--brick-per-led-research.md), [Altstrument music index](altstrument--trimui-brick.md)

- [Anbernic RG353V/RG353VS](anbernic--rg353v-rg353vs.md), [PCB report](reddit--rg353v-pcb-mic.md), [Nuxnik teardown](nuxnik--rg353v-disassembly.md), [iFixit speaker](ifixit--rg353v-speaker.md), [Linux patch](linux-rockchip--rg353v-vs-patch.md), [Linux ALSA PCM](linux--alsa-pcm.md), [Android audio input](android--audio-input.md)
- [dArkOS](darkos--build-rg353v.md), [ROCKNIX](rocknix--rg353.md), [ArkOS](arkos--repo.md)
- [KNULLI devices](knulli--supported-devices.md), [KNULLI TrimUI Brick](knulli--trimui-brick.md)

## Apps and existing reports

- [Jammr — Pocket Jam Station](benwager--jammr.md)
- [RHYTHM](r36s--rhythm.md), [PocketSynth (Harmonic Systems)](r36s--pocketsynth-harmonicsystems.md), [R36S programming guide](r36s--programming.md)
- [BrickWorld site](brickworld--site.md), [GitHub/source](brickworld--github.md)
- [ChooChooTracker](choochootracker--manual.md), [RG353V hardware report](reddit--choochootracker-mic-test.md), [GrainBrick README](grainbrick--readme.md), [Beta 2.0 release](grainbrick--2.0-release.md), [ECHOFIELD](echofield--readme.md), [TrackWerk](trackwerk--readme.md), [Pocket Synth](pocket-synth--readme.md)
- [TrimUI Brick Resources](trimui--resources.md), [Nerves RG40XX V](nerves--rg40xxv.md)
- [audio/ui](audio-ui--repo.md), [norns UI](norns--ui.md)

## TrimUI: SDKs, apps and architecture

- [Handkit](handkit--repo.md), [EUCLIDTRACK](euclidtrack--repo.md), [PolyBrik](polybrik--repo.md), [M8Tape](m8tape--repo.md)
- [TortOS Installer](tortos--installer.md), [TortOS/Buildroot report](reddit--tortos-cold-boot.md), [cross-compilation discussion](reddit--brick-cross-compilation.md)
- [TortOS OS](tortos--repo.md), [plastron/Buildroot](plastron--repo.md), [ChaOS](chaos--repo.md), [spruceOS](spruceos--repo.md), [oakMOSS](oakmoss--repo.md) — distinct OS/source cards; the existing TortOS Installer and spruceOS repository monitor are reused
- [Music Application Development thread](reddit--music-app-development-linux-boxes.md), [OZMA](reddit--ozma-groovebox.md), [RetroHub](reddit--retrohub-brick.md), [Rust UI](reddit--brick-rust-ui.md)
- [GrainBrick FAQ](reddit--grainbrick-faq-2026-11.md), [TruePOD USB DAC report](reddit--truepod-brick-pro-usb-dac.md), [Brick Pro USB-C failure report](reddit--brick-pro-usb-c-audio.md)

## TrimUI: known failures and measurements

- [NextUI #891: MIDI-only device as DAC](nextui--issue-891-midi-as-dac.md)
- [Brick Pro firmware #4: Wi-Fi freezes/reboots](brickpro--firmware-issue-4.md)
- [spruceOS #1616: idle speaker noise](spruceos--issue-1616-audio-noise.md)
- [trimui-fixes: explicit USB DAC routing](trimui-fixes--usb-dac.md)
- [MinUI-Zero playback-latency decisions](minui-zero--audio-latency.md)

## RG353V: system development

- [TurboRelic Yocto developer report](reddit--turborelic-yocto.md)

## R36S: operating systems, boards and USB

- [Arch R](r36s--arch-r.md), [archived ArkOS-R3XS](r36s--arkos-archive.md), [ArkOS4Clone](r36s--arkos4clone.md), [dArkOSRE-R36](r36s--darkosre.md)
- [clone reference](r36s--clones-wiki.md), [OTG community report](r36s--otg-reddit.md), [USB-gadget fixtures](r36s--usb-gadget-fixtures.md)

All durable external sources are in quarterly monitoring. One repository entry is sufficient for GrainBrick because it tracks the latest release/tag and key files; the immutable card for a specific release does not need a duplicate monitor target. Monitoring does not establish application, audio-input or compatibility behaviour.
