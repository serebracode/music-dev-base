# music-dev-base

[Русский](README.md) | [English](README.en.md)

**Music software development · Hardware research · Technical references**

A technical knowledge base for DSP, MIDI, audio programming, interfaces and programmable music hardware.

**Owner and maintainer:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

[Knowledge index](#knowledge-index) · [Hardware](#hardware-and-platforms) · [Software](#software-and-donor-projects) · [Research](#open-research) · [Sources](sources/README.en.md) · [Maintenance](maintenance/README.en.md)

## Latest update

**18 November 2026**

- added the [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md);
- updated GrainBrick to [Beta 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md);
- added the [software matrix](docs/software-examples/README.en.md) and [licence/donor map](docs/software-examples/licensing-and-donors.en.md);
- refined the RG353V microphone hardware path;
- quarterly monitoring covers **86 external sources**.

## Knowledge index

| Category | Scope |
| --- | --- |
| [Audio & DSP](sources/dsp/README.en.md) | synthesis, sampling, effects and audio I/O |
| [MIDI / SysEx](sources/midi-sysex/README.en.md) | protocols, messages and parameter exchange |
| [Audio frameworks](sources/audio-frameworks/README.en.md) | plug-in APIs, application frameworks and audio backends |
| [Hardware](docs/devices/README.en.md) | devices, firmware, specifications and protocols |
| [Platforms](docs/platforms/handheld-linux/README.en.md) | desktop, web, standalone and handheld Linux runtimes |
| [Interfaces](docs/ui/README.en.md) | desktop/plugin, touch, web and firmware UI |
| [Software](docs/software-examples/README.en.md) | applications, implementation examples and licences |
| [Research](#open-research) | experiments and unresolved questions |

## Hardware and platforms

| Device | Platform | Documentation |
| --- | --- | --- |
| [Elektron Digitone II](docs/devices/digitone-ii/README.en.md) | embedded instrument / Elektron firmware | manuals, MIDI/SysEx, tools and firmware research |
| [Akai MPC One G2](docs/devices/mpc-one-g2/README.en.md) | MPC Standalone | MPC OS, MIDI, projects and external VST2 SDK |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.en.md) | embedded sampler | MIDI, projects, DOOM OS and SP-ETC |
| [Anbernic RG353V](docs/platforms/handheld-linux/rg353v.md) | ARM64 Linux / Android | hardware, ALSA, microphone path and OS boundaries |
| [TrimUI Brick](docs/platforms/handheld-linux/apps-and-porting.md) | ARM64 / KNULLI | music apps, USB audio/MIDI and portability |
| [MOTU M2](docs/devices/motu-m2/README.en.md) | USB audio interface | audio I/O and measurement layer |
| [monome norns](docs/ui/norns-patterns.md) | Lua runtime / embedded UI | studies, scripts and interaction patterns |

## Software and donor projects

Complete catalogs: [software by platform](docs/software-examples/README.en.md) · [licences and donor suitability](docs/software-examples/licensing-and-donors.en.md)

| Project | Platform | Reuse |
| --- | --- | --- |
| ECHOFIELD | R36S / handheld Linux | **Permissive · MIT** — C/SDL2/ALSA donor |
| Pocket Synth | R36S / macOS | **Permissive · MIT** — C++/SDL2 donor |
| iPlug2 | desktop, mobile, web | **Permissive** — zlib-like terms; inspect bundled libraries |
| VSTGUI | desktop plug-ins | **Permissive** — BSD-style terms |
| LVGL / Dear ImGui / Nuklear | embedded and engineering UI | **Permissive** — MIT or an available alternative licence |
| audio/ui | Web Audio | **Permissive · MIT** — accessible controls |
| BrickWorld suite | TrimUI Brick / KNULLI | **Copyleft · GPL-3.0** |
| TrackWerk | KNULLI / Android | **Copyleft · GPL-3.0-or-later** |
| JUCE modules | desktop, mobile, plug-ins | **Conditional** — AGPLv3 or commercial licence; examples use ISC |
| GrainBrick | TrimUI Brick, RG40XXV / KNULLI | **Reference only** — original code is closed |

Source availability is not automatic permission to copy. Inspect the exact LICENSE at a pinned commit, file headers, dependencies, fonts, samples and assets.

## Open research

| ID | Subject | Evidence | Progress | Next action |
| --- | --- | --- | --- | --- |
| `MIC-RG353V-001` | RG353V built-in microphone | source-backed hardware path + external author report | Needs validation | [WAV/quality test and reboot persistence](docs/platforms/handheld-linux/mic-validation.md) |
| `MPC-G2-VST` | external VST2 on MPC One G2 | documented SDK; no G2 result | Open | [build, scan and load test on G2](docs/devices/mpc-one-g2/plugin-development.md) |
| `SOURCE-LICENSES` | reuse of code and assets | reviewed separately for each source | Ongoing | inspect LICENSE/NOTICE and dependencies before import |

**Evidence:** Documented · External report · Locally verified · Device verified · Hypothesis  
**Progress:** Open · Needs validation · Confirmed · Rejected · Closed · Ongoing

<details>
<summary><strong>Using this knowledge base</strong></summary>

1. Open a category in the [knowledge index](#knowledge-index).
2. Go to the device or platform profile.
3. Check Evidence, firmware/OS version and primary-source cards.
4. Do not transfer a conclusion to a neighbouring model without a separate test.

Agent rules: [AGENTS.md](AGENTS.md).

</details>

<details>
<summary><strong>Adding new sources</strong></summary>

- one URL — one source card;
- record date, verification method, version and licence;
- add the card to its section index and quarterly monitoring.

[Contribution workflow](CONTRIBUTING.md) · [Source-card template](templates/source.md)

</details>

<details>
<summary><strong>Research and validation</strong></summary>

Evidence strength and task progress are recorded separately. A hardware result requires model, OS/firmware, procedure, logs or artifacts and an observed outcome.

Open questions are not promoted to facts without reproducible validation.

</details>

<details>
<summary><strong>Automated monitoring</strong></summary>

Software and documentation are checked **quarterly — on 17 February, May, August and November**. Monitoring covers repositories, releases/tags, LICENSE, README, CHANGELOG, manuals, firmware/download pages and project sites.

Monitoring reports changes but does not install software or update knowledge automatically.

[Monitoring details](maintenance/README.en.md)

</details>
