# music-dev-base

[Русский](README.md) | [English](README.en.md)

## Latest update

**18 November 2026**

- added the [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md): BrickSampler, BrickLooper, BrickTape, BrickFX and BrickAmbientFX;
- updated GrainBrick to [Beta 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md);
- added the [software matrix](docs/software-examples/README.en.md) and [licence/donor map](docs/software-examples/licensing-and-donors.en.md);
- refined the RG353V microphone hardware path;
- quarterly monitoring covers **86 external sources**.

## Platforms and interfaces

| Platform | Material | Interface / boundary |
| --- | --- | --- |
| Windows, macOS, Linux | JUCE, iPlug2, VSTGUI, DSP and plug-in APIs | desktop and plug-in UI |
| iOS / macOS | AudioKitUI, AudioKit Controls | touch and SwiftUI |
| Browser / Web Audio | audio/ui, webaudio-controls, WAM | web controls and browser audio lifecycle |
| [MPC Standalone](docs/devices/mpc-one-g2/README.en.md) | MPC OS, MIDI, projects and VST2 SDK | touchscreen and Q-Links; G2 needs testing |
| [monome norns](docs/ui/norns-patterns.md) | Lua scripts, studies and UI library | encoders, keys and small display |
| [SP-404MKII](docs/devices/sp-404mkii/README.en.md) | MIDI, projects, DOOM OS and SP-ETC | experimental-firmware boundary |
| [Handheld Linux](docs/platforms/handheld-linux/README.en.md) | TrimUI Brick, RG353V, RG40XXV, R36S, KNULLI and ArkOS | ARM64, ALSA/SDL and physical controls |
| [Digitone II](docs/devices/digitone-ii/README.en.md) | documentation, SysEx, tools and firmware research | firmware-version dependent |
| [MOTU M2](docs/devices/motu-m2/README.en.md) | USB audio and measurement | not a firmware platform |

[Music-software interfaces](docs/ui/README.en.md) · [Device documentation](docs/devices/README.en.md)

## Software: use and licences

Priority goes to open-source projects suitable as code donors. Full review: [licences and donor suitability](docs/software-examples/licensing-and-donors.en.md).

| Class | Projects | Use |
| --- | --- | --- |
| **A — permissive** | ECHOFIELD, Pocket Synth, LVGL, Dear ImGui, Nuklear, audio/ui, AudioKit Controls, iPlug2, VSTGUI | primary donor pool; retain notices and inspect dependencies |
| **B — copyleft** | BrickWorld, TrackWerk | GPL-compatible products only |
| **C — conditional** | JUCE modules | AGPLv3 or commercial licence; examples use ISC |
| **D — reference only** | GrainBrick | closed code; do not copy implementation |

| Purpose | Examples | Platform |
| --- | --- | --- |
| Granular / sampler | GrainBrick 2.0, BrickSampler | TrimUI Brick / KNULLI; GrainBrick also RG40XXV |
| Loop station | BrickLooper | TrimUI Brick / KNULLI |
| Multitrack / tape | BrickTape | TrimUI Brick / KNULLI |
| Effects | BrickFX, BrickAmbientFX | TrimUI Brick / KNULLI, USB audio |
| Tracker / portable apps | ChooChooTracker, ECHOFIELD, TrackWerk, Pocket Synth | handheld Linux |
| Desktop plug-ins | JUCE, iPlug2 and VSTGUI examples | Windows, macOS, Linux |
| Web Audio | audio/ui, webaudio-controls, WAM | browser |
| Standalone plug-ins | MPC Plugin Builder examples | MPC Standalone |
| Device scripts / OS layers | norns studies, DOOM OS, SP-ETC | norns, SP-404MKII |

[Complete software matrix](docs/software-examples/README.en.md)

## Checks and workflow

**Software and documentation are checked quarterly:** 17 February, May, August and November. Monitoring tracks repositories, releases/tags, LICENSE, README, CHANGELOG, manuals, firmware/download pages and project sites.

[Update monitoring](maintenance/README.en.md) · [Source catalog](sources/README.en.md) · [Adding material](CONTRIBUTING.md) · [Agent rules](AGENTS.md)

### Open checks

| ID | Check needed | Section |
| --- | --- | --- |
| MIC-RG353V-001 | RG353V microphone WAV/quality test and persistence | [protocol](docs/platforms/handheld-linux/mic-validation.md) |
| MPC-G2-VST | External VST2 installation and load test on MPC One G2 | [profile](docs/devices/mpc-one-g2/plugin-development.md) |
| SOURCE-LICENSES | LICENSE/NOTICE before copying code or assets | [rules](CONTRIBUTING.md) |

Statuses: **documented** · **tested locally** · **tested on device** · **open**.
