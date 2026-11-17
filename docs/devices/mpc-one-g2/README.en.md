# Akai MPC One G2 / MPC OS

[RU](README.md) | [EN](README.en.md)

This section distinguishes the G2 model from general MPC-family material. Its main practical focus is external plugins: MPC OS 3.10.1+ can load third-party VST2-compatible Linux shared libraries through **External Plugin Support**. That does not mean that an arbitrary desktop VST2/VST3 can be copied across unchanged.

## Knowledge map

- [MPC plugin development](plugin-development.md) — ABI, two ARM architectures, manifest, UI, Q-Links, state, CPU, and a safe development loop.
- [Plugin Builder SDK route](plugin-builder-sdk.md) — the minimal path from C++/DSP to an SD/USB package.
- [MIDI, projects and formats](project-and-midi.md) — material separate from the SDK and facts not yet verified for G2.
- [Official documents](official.md) — version and primary-source register.
- [Sources and tools](../../../sources/devices/akai/README.en.md).

## Compatibility boundary

The official [MPC Plugin SDK README](https://github.com/inmusic-software/mpc-plugin-builder-sdk) explicitly lists **MPC One** and **One+** as 32-bit targets, but does not name MPC One G2. G2 is therefore marked *hardware verification required*: build and run an example on the actual device before claiming support.

## Safety

An external plugin runs inside the MPC application process: a defect may freeze or restart the device. Save projects, use a copy of the drive, and begin with the host simulator and SDK examples. Do not install unknown binaries or present untested code as G2-compatible.
