# music-dev-base

[Русский](README.md) | [English](README.en.md)

A personal, structured knowledge base for music-software development: DSP, plugins, MIDI, interfaces, protocols and programmable devices. It stores original notes and verifiable source cards — not mirrors of external code, firmware or documentation.

## Knowledge-base state

**Current as of 18 November 2026.** The base covers DSP, MIDI/SysEx, audio frameworks, UI, software examples by platform, devices and portable Linux platforms. **86 external sources** are in quarterly monitoring; it signals changes but never updates knowledge automatically.

| Area | What is here | Key status |
| --- | --- | --- |
| [Software examples by platform](docs/software-examples/README.en.md) | desktop plug-ins, Apple, web, MPC, norns, SP-404MKII and handheld Linux | unified matrix; GrainBrick Beta 2.0 and the BrickWorld suite verified |
| [Interfaces](docs/ui/README.en.md) | desktop/plugin, web, firmware, norns and stack selection | principles and primary sources |
| [Digitone II](docs/devices/digitone-ii/README.en.md) | documentation, SysEx, tools and research | firmware-version dependent |
| [MPC One G2 / MPC OS](docs/devices/mpc-one-g2/README.en.md) | MIDI, projects, external VST2 plugin SDK | G2 compatibility needs hardware testing |
| [SP-404MKII](docs/devices/sp-404mkii/README.en.md) | MIDI, projects and OS layers including DOOM OS | alternative firmware is experimental |
| [MOTU M2](docs/devices/motu-m2/README.en.md) | USB audio and measurement layer | not a firmware section |
| [Handheld Linux](docs/platforms/handheld-linux/README.en.md) | RG353V, Android/Linux OS boundaries, ALSA, UI and apps | voice capture is author-reported on one ArkOS-based setup; independent WAV/quality test is **open** |

“Documented” means the claim occurs in a source, not that code or hardware was tested. A hardware claim always needs model + OS/firmware + version + observed result.

## Starting point for people and agents

1. Read the **knowledge-base state** and select a route below.
2. Open a device or platform profile, then its primary sources.
3. Treat `open`, “hypothesis” and “documented” as distinct statuses; do not promote them without a test.
4. Add a new result as an original note or source card, with model, OS/firmware, version and verification method.
5. After a material change, update this page: state, open checks and routes.

## Open-check register

| ID | What is missing | Next step | Section |
| --- | --- | --- | --- |
| `MIC-RG353V-001` | Independent WAV/quality test and reboot persistence for RG353V mic | Repeat the author report with raw WAV, OS build, ALSA route and logs | [protocol](docs/platforms/handheld-linux/mic-validation.md) |
| `MPC-G2-VST` | Install and load-test result for an external VST2 on MPC One G2 | Build, scan and test on G2 | [profile](docs/devices/mpc-one-g2/plugin-development.md) |
| `SOURCE-LICENSES` | Permission to reuse third-party code, firmware or assets | Check a concrete LICENSE/NOTICE before import | [rules](CONTRIBUTING.md) |

## Quick routes

| Goal | Go to |
| --- | --- |
| Find a software or architecture example for a target platform | [Music-software examples by platform](docs/software-examples/README.en.md) |
| Find DSP, MIDI/SysEx, a plugin API or an individual source | [Source catalog](sources/README.en.md) |
| Design VST/AU/web/firmware UI | [Music-software interfaces](docs/ui/README.en.md) |
| Develop for a portable ARM/Linux device | [Handheld Linux platforms](docs/platforms/handheld-linux/README.en.md) |
| Check source version, availability or licence | [Source cards](sources/README.en.md) → [quarterly monitoring](maintenance/README.en.md) |
| Work with a particular device | [Device documentation](docs/devices/README.en.md) |
| Add a research result or a new topic | [Contribution workflow](CONTRIBUTING.md) and [source-card template](templates/source.md) |
| Work with a device safely | read its profile, test plan and limits first |

## Knowledge map

### Topics and sources

- [Music-software examples by platform](docs/software-examples/README.en.md)
- [DSP](sources/dsp/README.en.md)
- [MIDI / SysEx](sources/midi-sysex/README.en.md)
- [Audio frameworks and plugin APIs](sources/audio-frameworks/README.en.md)
- [Music-software interfaces](docs/ui/README.en.md) · [sources](sources/ui/README.en.md)
- [Handheld Linux platforms](docs/platforms/handheld-linux/README.en.md) · [sources](sources/platforms/handheld-linux/README.en.md)

### Devices

- [Elektron Digitone II](docs/devices/digitone-ii/README.en.md) · [Elektron sources](sources/devices/elektron/README.en.md)
- [Akai MPC One G2 / MPC OS](docs/devices/mpc-one-g2/README.en.md) · [Akai sources](sources/devices/akai/README.en.md)
- [Roland SP-404MKII](docs/devices/sp-404mkii/README.en.md) · [Roland sources](sources/devices/roland/README.en.md)
- [MOTU M2](docs/devices/motu-m2/README.en.md)

### Maintaining the base

- [Complete source catalog](sources/README.en.md)
- [Quarterly external-source monitoring](maintenance/README.en.md)
- [Source-card template (Russian)](templates/source.md)
- [Contribution workflow (Russian)](CONTRIBUTING.md)
- [Working rules (Russian)](AGENTS.md)

## Reading status labels

- **documented** — a primary source makes the claim;
- **tested locally** — reproduced outside the target device;
- **tested on device** — model, OS/firmware, procedure and result are recorded;
- **hypothesis / open** — unresolved; do not use as fact.

After every material addition, both root READMEs are updated with the state, quick route and affected sections. Full individual-source listings stay in their catalogs: this keeps the entry page readable without hiding any card.