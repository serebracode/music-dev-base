# Handheld Linux platforms for music software

[RU](README.md) | [EN](README.en.md)

This is a **development-platform** section, not a game-console catalog. Its shared layer is ARM64 Linux, ALSA, SDL, input abstraction, cross compilation, application delivery, small displays, power and CPU limits. Device profiles record only what is evidenced for a particular model and OS version.

## Material

- [RG353V: profile and evidence boundary](rg353v.md)
- [Operating systems, SDKs and compatibility matrix](os-and-sdks.md)
- [Audio input and firmware](audio-and-firmware.md)
- [Built-in microphone validation protocol](mic-validation.md)
- [Apps, UI and portability](apps-and-porting.md)
- [Rights and safe reuse](rights-and-reuse.md)
- [Handheld-platform sources](../../../sources/platforms/handheld-linux/README.en.md)

## Shared versus device-specific

Toolchains, SDL/ALSA, 640×480 UI techniques and the deploy/test cycle may be shared. Audio cards, microphone wiring, mixer controls, distribution, input map, ABI and power profile are not. A result on TrimUI Brick, R36S or RG40XX V does not establish the same result on RG353V.

## RG353V status

Kernel and OS sources establish an RK817/ALSA driver path and a microphone-path configuration choice. A reproducible Linux recording from the **built-in** RG353V microphone has not yet been demonstrated. This is an open task, not a negative result.
