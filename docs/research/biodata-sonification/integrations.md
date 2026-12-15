# Biodata integrations

## Rule

The sensor host emits raw/feature data; the musical target receives a documented MIDI/OSC/CV contract. A target's MIDI host/device role, channel, CC/NRPN/SysEx and clock behavior must be confirmed from its official documentation before implementation.

| Target | Candidate path | Not assumed |
| --- | --- | --- |
| Digitone II | USB/DIN MIDI CC or documented parameter mapping | direct sensor protocol, BLE, undocumented SysEx |
| SP-404MKII | MIDI CC/notes or external host | arbitrary sample/project writes |
| MPC One G2 | USB MIDI and plugin/DAW-side mapping | firmware API or VST running on standalone hardware |
| Ableton Live | USB MIDI/OSC/MIDI remote or Max integration | plant-specific semantics |

Keep an adapter per target; log channel, timestamp, dropped events, note-off/panic and transport state.
