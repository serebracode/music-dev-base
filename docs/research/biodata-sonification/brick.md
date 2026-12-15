# Biodata Sonification on ordinary TrimUI Brick

## Status matrix

| Capability | Status | What must be checked |
| --- | --- | --- |
| replay CSV/JSON | candidate | SDL/Python/Rust runtime, storage path |
| USB serial from ESP32/RP2040 | candidate | kernel gadget/host, permissions, device node |
| USB MIDI | unverified | USB host mode, ALSA sequencer, class driver |
| BLE MIDI | unverified | radio/OS support; do not assume |
| Wi‑Fi UDP/OSC/MQTT | unverified | firmware, network stack and battery cost |
| direct audio output | platform-dependent | ALSA device, sample format, latency |
| 1024×768 UI | documented context | verify actual compositor and scaling |

## Proposed split

ESP32/RP2040 performs electrode acquisition, calibration and optional MIDI. Brick receives timestamped serial/USB data, runs mapping/replay and SDL audio/UI. Keep sensor ingest, event policy and audio render in separate queues. First prototype should use recorded data, then synthetic signals, then live input.

## Diagnostics to run on a real Brick

Record OS/firmware and outputs of `uname -a`, `cat /proc/asound/cards`, `aplay -l`, `lsusb`, `ip link`, `bluetoothctl show`, and the actual serial/MIDI device enumeration. These are a test plan, not completed tests.
