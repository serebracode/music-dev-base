# Digitone II firmware development and research

Reviewed 2026-11-19 at upstream commit `0394bbd627e40c8beb6a39e2ff368dad81d9afc0`.

[angellinares/dn2_firmware_explore](../../../sources/devices/elektron/angellinares--dn2-firmware-explore.md) is an unofficial, reproducible toolchain for inspecting, guarded modification, rebuilding and testing a user-supplied Elektron firmware image. It stores no original or modified Elektron firmware.

## Scope and architecture

The readers cover Digitone II, Digitone and Digitone Keys. The current mod set primarily targets Digitone II OS 1.11; results must not be carried to 1.12 without a version-specific check.

`.syx` transport decodes into an ELE3 container with raw or aPLib-compressed sections. MAIN OS is big-endian ColdFire V4e at `0x40000400`; section 7 is a SHARC+ DSP boot stream. DN2 uses HMAC-SHA256 integrity. The tool rebuilds offsets, checksums and signatures.

## Tooling and safety model

`dnfw` provides inspect, extract, build, diff, stock comparison, guarded patches, declared mods, a two-order compatibility matrix, parameter/symbol/disassembly tools, SHARC inspection and Waverider table tools. Python 3.11 is sufficient; an optional Rust packer must produce identical bytes.

Browser tools run locally and are tested for byte-for-byte parity with the CLI. Expected-byte guards reject the wrong baseline. The project reopens and verifies every output before writing it.

## Mod families

The documented OS 1.11 set includes LFO4, extra arp modes, FX modulation destinations, new LFO waves, MIDI arpeggiation, layered MIDI, arp parameter locks, custom transient samples, a shorter DSP send loop, LFO ONE/HALF fixes, workflow protections and Waverider, an experimental sixth wavetable machine.

Evidence varies: many core mods are marked hardware-confirmed; some rely on external reports or emulator checks; Waverider remains alpha/beta. A generated matrix tests every mod pair in both orders and records whether it is compatible, order-dependent or conflicting.

## Related emulator reference

[digiemu](emulation.en.md) is a full firmware emulator and headless checker for Digitakt/Digitone mk1 and Model:Cycles/Samples. Its CI, timing and evidence methodology is useful, but it is not a confirmed DN2 target; never transfer mk1 symbols, addresses or results to Digitone II.

## Verification and recovery

Checks are layered: integrity, emulator boot from reset, audio-engine save/load, ColdFire encoding validation, per-mod harnesses, SHARC-vs-Python reference tests, frame-word census, a written device test plan and owner-run hardware validation. Emulator storage is incomplete, so it cannot validate +Drive behaviour.

Back up the +Drive with DNX, prove stock recovery first, keep the original OS and checksum, and use the Early Start-up Menu over MIDI DIN for recovery. Upstream states that USB MIDI is not the bootloader recovery route. Agents must never flash the instrument.

## Licence

The project is AGPL-3.0-or-later. Treat it as a copyleft/reference source, not a permissive donor for closed products. Third-party notices and compatibility requirements apply.

[Full Russian technical map](firmware-development.md) · [Repository](../../../sources/devices/elektron/angellinares--dn2-firmware-explore.md) · [Browser tools](../../../sources/devices/elektron/angellinares--dn2-firmware-explore-site.md)
