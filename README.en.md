# music-dev-base

[Русский](README.md) | [English](README.en.md)

A personal, structured knowledge base for music-software development: DSP, plugins, MIDI, interfaces, protocols and programmable devices. It stores original notes and verifiable source cards — not mirrors of external code, firmware or documentation.

## Knowledge-base state

**Current as of 17 November 2026.** The base covers DSP, MIDI/SysEx, audio frameworks, UI, devices and portable Linux platforms. **77 external sources** are in quarterly monitoring; it signals changes but never updates knowledge automatically.

| Area | What is here | Key status |
| --- | --- | --- |
| [Interfaces](docs/ui/README.en.md) | desktop/plugin, web, firmware, norns and stack selection | principles and primary sources |
| [Digitone II](docs/devices/digitone-ii/README.en.md) | documentation, SysEx, tools and research | firmware-version dependent |
| [MPC One G2 / MPC OS](docs/devices/mpc-one-g2/README.en.md) | MIDI, projects, external VST2 plugin SDK | G2 compatibility needs hardware testing |
| [SP-404MKII](docs/devices/sp-404mkii/README.en.md) | MIDI, projects and OS layers including DOOM OS | alternative firmware is experimental |
| [MOTU M2](docs/devices/motu-m2/README.en.md) | USB audio and measurement layer | not a firmware section |
| [Handheld Linux](docs/platforms/handheld-linux/README.en.md) | RG353V, Android/Linux OS boundaries, ALSA, UI and apps | RG353V built-in mic on Linux is **open** pending a reproducible WAV test |

“Documented” means the claim occurs in a source, not that code or hardware was tested. A hardware claim always needs model + OS/firmware + version + observed result.

[Open the interactive status dashboard →](dashboard/index.html)

## Quick routes

| Goal | Go to |
| --- | --- |
| Find DSP, MIDI/SysEx, a plugin API or an individual source | [Source catalog](sources/README.en.md) |
| Design VST/AU/web/firmware UI | [Music-software interfaces](docs/ui/README.en.md) |
| Develop for a portable ARM/Linux device | [Handheld Linux platforms](docs/platforms/handheld-linux/README.en.md) |
| Check source version, availability or licence | [Source cards](sources/README.en.md) → [quarterly monitoring](maintenance/README.en.md) |
| Work with a particular device | [Device documentation](docs/devices/README.en.md) |
| Add a research result or a new topic | [Contribution workflow](CONTRIBUTING.md) and [source-card template](templates/source.md) |
| Work with a device safely | read its profile, test plan and limits first |

## Knowledge map

### Topics and sources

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
