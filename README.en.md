# music-dev-base

[Русский](README.md) | [English](README.en.md)

## 0. Latest update

**18 November 2026**

- added and verified the [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md): BrickSampler, BrickLooper, BrickTape, BrickFX and BrickAmbientFX;
- updated GrainBrick to [Beta 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md);
- created a unified [music-software matrix by platform](docs/software-examples/README.en.md) and [donor-licence map](docs/software-examples/licensing-and-donors.en.md);
- recorded the RG353V built-in microphone hardware path and a separate validation protocol;
- quarterly monitoring now covers **86 external sources**.

This block is updated after every material change: the date states the knowledge-base revision, and the list explains exactly what was added or revised.

## 1. Knowledge base: platforms and interfaces

A personal, structured knowledge base for music-software development: DSP, plug-ins, MIDI, interfaces, protocols and programmable devices. It stores original notes and verifiable source cards — not mirrors of external code, firmware or documentation.

| Platform / environment | What is covered | Interface and constraints |
| --- | --- | --- |
| Desktop and plug-in hosts: Windows, macOS, Linux | JUCE, iPlug2, VSTGUI, DSP and plug-in APIs | mouse/keyboard, system windows, dense visualisation, accessibility |
| Apple native: iOS and macOS | AudioKitUI, AudioKit Controls | touch, SwiftUI controls, native state/data flow |
| Browser / Web Audio | audio/ui, webaudio-controls, WAM API | browser lifecycle, permissions, accessible web controls |
| [MPC Standalone](docs/devices/mpc-one-g2/README.en.md) | MPC OS, projects, MIDI and the external VST2 SDK | touchscreen, pages and 16 Q-Links; G2 needs a hardware test |
| [monome norns](docs/ui/norns-patterns.md) | studies, Lua scripts and UI library | encoders, keys, redraw loop and small display |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.en.md) | MIDI, projects, DOOM OS, SP-ETC and other OS layers | pads, fixed workflow and experimental-firmware boundary |
| [Handheld Linux](docs/platforms/handheld-linux/README.en.md) | TrimUI Brick, RG353V, RG40XXV, R36S, KNULLI, ArkOS and ALSA/SDL | physical controls, 640×480/small displays, ARM64 and audio routing |
| [Elektron Digitone II](docs/devices/digitone-ii/README.en.md) | documentation, SysEx, tools and firmware research | hardware controls; behaviour is firmware-dependent |
| [MOTU M2](docs/devices/motu-m2/README.en.md) | USB audio and measurement layer | not a firmware platform |

The primary design section is [Music-software interfaces](docs/ui/README.en.md). Select the interaction environment and input method before choosing the UI stack or visual aesthetic.

## 2. Software by use, platform and licence

The first priority is **open-source software suitable as a code donor**. Detailed obligations are in [Licences and donor suitability](docs/software-examples/licensing-and-donors.en.md).

| Priority | Projects | Meaning |
| --- | --- | --- |
| A — permissive | ECHOFIELD, Pocket Synth, LVGL, Dear ImGui, Nuklear, audio/ui, AudioKit Controls, iPlug2, VSTGUI | primary donor pool; usually notice-based, but verify the exact LICENSE, file headers and dependencies |
| B — copyleft | BrickWorld suite, TrackWerk | donors only for a GPL-compatible product that fulfils source-distribution obligations |
| C — conditional | JUCE modules | AGPLv3 or a commercial licence; JUCE examples separately use ISC |
| D — reference only | GrainBrick | original code is closed: study product ideas, but do not copy implementation |

The complete use/platform/compatibility table is [Music-software examples by platform](docs/software-examples/README.en.md).

| Use | Examples | Target platform |
| --- | --- | --- |
| Granular synthesis and sampling | GrainBrick 2.0, BrickSampler | TrimUI Brick / KNULLI; GrainBrick is also confirmed on RG40XXV |
| Loop station | BrickLooper | TrimUI Brick / KNULLI |
| Multitrack / tape recorder | BrickTape | TrimUI Brick / KNULLI |
| Stereo and ambient effects | BrickFX, BrickAmbientFX | TrimUI Brick / KNULLI, USB audio input |
| Tracker and portable music apps | ChooChooTracker, ECHOFIELD, TrackWerk, Pocket Synth | handheld Linux; compatibility is model and OS-image specific |
| Desktop plug-ins and applications | JUCE, iPlug2 and VSTGUI examples | Windows, macOS, Linux and plug-in hosts |
| Apple-native audio UI | AudioKitUI, AudioKit Controls | iOS / macOS |
| Web Audio | audio/ui, webaudio-controls, WAM | browser |
| Standalone external plug-ins | MPC Plugin Builder examples | MPC Standalone; MPC One G2 still needs testing |
| Device scripts / OS layers | norns studies, DOOM OS, SP-ETC | norns and SP-404MKII; experimental boundary |

A framework, SDK example, finished application and experimental firmware are different statuses. Source availability does not establish compatibility with a neighbouring device.

## 3. Checks, sources and workflow

### What is checked quarterly

**Software and documentation are checked quarterly** on 17 February, May, August and November. [Automated monitoring](maintenance/README.en.md) tracks:

- GitHub repositories: default-branch commit, latest release, latest tag and key README/CHANGELOG/LICENSE files;
- official manuals, support pages, firmware/download pages and PDFs;
- application sites and published versions when releases are distributed outside GitHub Releases.

Monitoring reports changes, disappearance and access errors, but does not install software, execute firmware or update knowledge automatically. Every signal requires manual review of version, licence, model and compatibility.

### Open-check register

| ID | What is missing | Next step | Section |
| --- | --- | --- | --- |
| MIC-RG353V-001 | Independent WAV/quality test and reboot persistence for the RG353V mic | Repeat the author report with raw WAV, OS build, ALSA route and logs | [protocol](docs/platforms/handheld-linux/mic-validation.md) |
| MPC-G2-VST | Install and load-test result for an external VST2 on MPC One G2 | Build, scan and test on G2 | [profile](docs/devices/mpc-one-g2/plugin-development.md) |
| SOURCE-LICENSES | Permission to reuse third-party code, firmware or assets | Check the exact LICENSE/NOTICE before import | [rules](CONTRIBUTING.md) |

### Quick routes

| Goal | Go to |
| --- | --- |
| Select a platform or interface model | [Platforms above](#1-knowledge-base-platforms-and-interfaces) · [Interfaces](docs/ui/README.en.md) |
| Find software by use and platform | [Example matrix](docs/software-examples/README.en.md) |
| Find DSP, MIDI/SysEx, a plug-in API or individual source | [Source catalog](sources/README.en.md) |
| Work with a portable ARM/Linux device | [Handheld Linux](docs/platforms/handheld-linux/README.en.md) |
| Work with a particular device | [Device documentation](docs/devices/README.en.md) |
| Check updates | [Quarterly monitoring](maintenance/README.en.md) |
| Add new research | [Contribution workflow](CONTRIBUTING.md) · [source-card template](templates/source.md) |
| Read agent rules | [AGENTS.md](AGENTS.md) |

### Source map

- [DSP](sources/dsp/README.en.md)
- [MIDI / SysEx](sources/midi-sysex/README.en.md)
- [Audio frameworks and plug-in APIs](sources/audio-frameworks/README.en.md)
- [Interfaces](sources/ui/README.en.md)
- [Handheld Linux](sources/platforms/handheld-linux/README.en.md)
- [Elektron](sources/devices/elektron/README.en.md)
- [Akai](sources/devices/akai/README.en.md)
- [Roland](sources/devices/roland/README.en.md)

### Reading status labels

- **documented** — a primary source makes the claim;
- **tested locally** — reproduced outside the target device;
- **tested on device** — model, OS/firmware, procedure and result are recorded;
- **hypothesis / open** — unresolved and must not be treated as fact.
