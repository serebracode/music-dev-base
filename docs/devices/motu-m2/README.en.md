# MOTU M2

[RU](README.md) | [EN](README.en.md)

The MOTU M2 is an audio interface, not a programmable sampler or synth. Its section is intentionally smaller: USB audio, drivers, clock/latency, and reproducible measurements are useful; no device-specific MIDI/SysEx protocol or firmware-research body has been found for it yet.

## For music-software development

- Use it as a USB Audio Class-compliant device where the OS supports that path; the class-compliant route is especially useful for macOS tests.
- On Windows, test the native MOTU driver/ASIO path separately from any class-compliant path: they are different backend and latency conditions.
- Record sample rate, buffer size, bit depth, input gain, monitoring route, and driver version for each measurement.
- Do not treat one round-trip latency result as an inherent property of the model without OS, driver, DAW/API, and buffer data.

## Knowledge boundary

Unlike Digitone II, MPC, and SP-404MKII, the current material does not expose an open device protocol or project format worth a deep reverse-engineering section. This section will grow only with verified audio-I/O, driver-behaviour, and test-method notes.

## Sources

- [MOTU M2 user guide](https://motu.com/en-us/download/product/487?download=2268&product=481) — verify document and driver currency before testing.
- [MOTU downloads](https://motu.com/en-us/download/) — primary location for drivers and firmware.

Do not archive drivers or PDFs in Git without the manufacturer's permission and a dedicated retention policy.
