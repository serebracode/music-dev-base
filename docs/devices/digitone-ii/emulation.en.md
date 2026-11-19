# Firmware emulation: digiemu and the Digitone II boundary

[RU](emulation.md) | [EN](emulation.en.md)

Reviewed: 2026-11-19. Source: [elekloader/digiemu](../../../sources/devices/elektron/elekloader--digiemu.md), commit `6f2d619fd1bc9579a62868688fc6bdd1dcf844db`.

digiemu is a full emulator for tested Digitakt mk1 1.53, Digitone mk1 1.43/1.44, Model:Cycles 1.13 and Model:Samples 1.13 firmware. It models ColdFire execution, panel/display, +Drive, MIDI and live 48 kHz audio; Digitone mk1 also runs its firmware FM voice engine on a second emulated CPU.

It is valuable as a reference for headless firmware CI, stock/custom comparison, native timing, layered audio/MIDI/storage tests and explicit Documented/Measured/Inferred evidence.

## Digitone II boundary

The current digiemu product does **not** list Digitone II as a supported target. It is derived from m-dwyer/digikit and retains upstream Digitakt II/Digitone II paths, but its published and tested configurations are mk1/Model devices; other Elektron products are currently rejected by its frontend.

Use [dn2_firmware_explore](firmware-development.en.md) for DN2 containers, modifications and emulator gates. Never transfer mk1 addresses, symbols, timing or observed behaviour to Digitone II.

The code is GPL-2.0-or-later. User-supplied Elektron firmware must not enter this knowledge base, CI artifacts or public fixtures.

[Source card](../../../sources/devices/elektron/elekloader--digiemu.md)

## Correction: a separate digikit route is available

2026-11-19: m-dwyer/digikit redirects to [ElekLabs/digikit](../../../sources/devices/elektron/eleklabs--digikit.md). Its reviewed documentation explicitly includes DN2 1.12. The independently downloaded official SYX matches its documented hash. Local stock 1.12 boot/render now passed: [18 captures across six series](display-atlas-1.12.md); audio and hardware remain untested. The digiemu limitation above does not rule out DN2 emulation. [Evidence and limits](display-grammar.md).
