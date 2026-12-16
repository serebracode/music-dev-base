# Handheld Linux platforms for music software

[RU](README.md) | [EN](README.en.md)

This is a **development-platform** section, not a game-console catalog. Its shared layer is ARM64 Linux, ALSA, SDL, input abstraction, cross compilation, application delivery, small displays, power and CPU limits. Device profiles record only what is evidenced for a particular model and OS version.

## Material

- [TrimUI Brick: hardware capabilities, sensors and diagnostic plan](trimui-brick-hardware-capabilities.md) (Russian)

- [R36S: experimental music-platform profile](r36s.md) (Russian; technical identifiers are preserved)
- [R36S: Linux, toolchains and delivery](r36s-development.md) (Russian)
- [R36S: hardware variants, clones and DTB](r36s-hardware-variants.md) (Russian)
- [R36S: open music software](r36s-open-music.md) (Russian)
- [R36S: device-validation plan](r36s-validation.md) (Russian)
- [R36S and neighbouring handheld platforms](r36s-comparison.md) (Russian)
- [TrimUI Brick / Brick Pro development field guide](trimui-brick-development.md) (Russian; technical identifiers are preserved)
- [TrimUI Brick: OS images, spruceOS/oakMOSS, TortOS/ChaOS and internal eMMC](trimui-brick-os-and-emmc.md) (Russian; verified source links)
- [RG353V: profile and evidence boundary](rg353v.md)
- [RG353V: microphone and PCB](hardware-forensics.md)
- [Operating systems, SDKs and compatibility matrix](os-and-sdks.md)
- [Audio input and firmware](audio-and-firmware.md)
- [Built-in microphone validation protocol](mic-validation.md)
- [Apps, UI and portability](apps-and-porting.md)
- [Rights and safe reuse](rights-and-reuse.md)
- [Handheld-platform sources](../../../sources/platforms/handheld-linux/README.en.md)

## Shared versus device-specific

Toolchains, SDL/ALSA, 640×480 UI techniques and the deploy/test cycle may be shared. Audio cards, microphone wiring, mixer controls, distribution, input map, ABI and power profile are not. A result on TrimUI Brick, R36S or RG40XX V does not establish the same result on RG353V.

## RG353V status

Kernel and OS sources establish an RK817/ALSA driver path and a microphone-path configuration choice. The ChooChooTracker author reports successful voice recording on an RG353V / ArkOS-based 4.19.172 setup after enabling Main Mic. An independent WAV test, reboot persistence, quality and portability across images remain open.

## TrimUI Brick / Brick Pro status

The platform map now separates application, SDK, OS and hardware evidence. Start a new project with the [TrimUI development field guide](trimui-brick-development.md): it covers audio/MIDI enumeration, failure cases, donors, UI patterns and the device-test programme. Critical open questions remain Brick Pro Wi-Fi stability, the exact USB Audio matrix, live/MIDI latency and licences for several promising repositories.

