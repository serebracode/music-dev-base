# Biodata source matrix

| Source | Class | What was inspected | Reuse / status |
| --- | --- | --- | --- |
| electricityforprogress/MIDIsprout | Arduino active conductance, MIDI firmware/design | README and upstream repository | MIT; primary implementation |
| electricityforprogress/BiodataSonificationBreadboardKit | breadboard Arduino shield, BOM/code | README and repository | license needs separate verification |
| electricityforprogress/BiodataFeather | ESP32/Feather, BLE/RTP-MIDI, menu/config | README and repository | MIT per issue; verify exact files |
| leetronics/midi-biodata | KiCad, Gerber, FreeCAD, firmware variants | README and repository | MIT firmware/hardware basis; CC0 enclosure except logo |
| toonhuysmans/pocket-scion-synth | RP2040 clean-room firmware, stats, Euclidean/PRA32-U, PIO/DMA | README, docs/src/tests target | MIT; independent implementation; preserve provenance |
| hook-365/plantpulse-hardware | ESP32 + ADS1115 differential raw voltage, MQTT | README, wiring/BOM | hardware/input open; engine closed |
| Lessnullvoid/Pulsum-Plantae | analog track, electrodes, OSC, granular synthesis | source link availability | inspect further; do not overclaim |
| QuinnFreedman/modular/Biodata | Eurorack CV/gate, PCB/BOM/firmware | upstream module tree and site | verify module-specific license |
| matsunaaa/plant-synth | ESP32-S3, divider, smoothing, USB MIDI | README/wiring | inspect license and dependencies |
| RominaSR/SonicPlants | UDP, visualization, CSV, MIDI | README | inspect license; reference |
| RominaSR/arduino-raspberrypi-plant-sonification | Arduino→Raspberry Pi→RNBO | README and structure | inspect license; educational reference |
| rohitbams/Plant-Synthesiser | 555/Arduino, statistics, MIDI | README and cited method | commercial reuse restrictions to verify |
| dianeschuh/myceliumgarden | Max/ambisonic installation, simulated signal | README/releases | artistic reference; Max/assets separate |
| Alchemist77/fungi-robot-control | fungal signal acquisition/event detection, robot rhythm | README/paper link | research control; not a sonification engine |
| luminis-foundation/mycosense | dashboard, ESP32/Pi scaffold, rolling/FFT/entropy | README and tree claims | scaffold/demo; validate code and data |
| pocketscion.com | commercial Pocket SCION reference | official site | proprietary/reference-only |
| PMC11995700, S2589004225017456, PMC9673936 | scientific controls | papers to cite per claim | evidence for measurement limits, not musical mapping |

Every row needs a later pinned commit/tag, file/function permalink and licence check before code reuse.
