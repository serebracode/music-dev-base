# music-dev-base

[Русский](README.md) · [English](README.en.md)  
**Owner and maintainer:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

A technical knowledge base for DSP, MIDI, plug-ins, interfaces and programmable music hardware.

[Knowledge](#knowledge-map) · [Hardware](#hardware-and-runtimes) · [Donors](#open-components-and-donors) · [Research](#research-queue) · [Sources](sources/README.en.md) · [Monitoring](maintenance/README.en.md)

> [!NOTE]
> **Updated 19 November 2026.** Added the [Digitone II display grammar](docs/devices/digitone-ii/display-grammar.md): stock/custom boundaries and the DN2-DISPLAY-001 atlas plan. Downloaded official OS 1.12, verified SHA-256 and inspected manual AMP/FX illustrations; booted stock 1.12 in ElekLabs/digikit and inspected [18 captures across six parameters](docs/devices/digitone-ii/display-atlas-1.12.md). Added Rhythmer OS for MPC Sample and sound-visualization research covering signal, descriptors, performance state and semantic geometry. Quarterly monitoring covers **143 external sources**.

## Knowledge map

| Area | Go to | Scope |
| --- | --- | --- |
| Research | [map](docs/research/README.en.md) | timbre, perception, language, audio models and datasets |
| Audio & DSP | [sources](sources/dsp/README.en.md) | synthesis, sampling, effects and audio I/O |
| MIDI / SysEx | [sources](sources/midi-sysex/README.en.md) | protocols, messages and parameter exchange |
| Frameworks | [catalog](sources/audio-frameworks/README.en.md) | plug-in APIs, app frameworks and audio backends |
| Hardware | [devices](docs/devices/README.en.md) | firmware, specifications and protocols |
| Platforms | [handheld Linux](docs/platforms/handheld-linux/README.en.md) | OS, runtime, ARM64 and ALSA/SDL |
| Interfaces | [UI research](docs/ui/README.en.md) | desktop, touch, web, firmware and modular UI |
| Agent skills | [catalogue](docs/agent-skills/README.en.md) | software, Web Audio and interface-development skills |
| Software | [matrix](docs/software-examples/README.en.md) | applications, examples and licensing |

## Hardware and runtimes

| Profile | What it contains |
| --- | --- |
| [Elektron Digitone II](docs/devices/digitone-ii/README.en.md) | manuals, MIDI/SysEx, tools and firmware research |
| [Akai MPC Sample / Rhythmer OS](docs/devices/mpc-sample/README.en.md) | open beta groovebox layer, engines, GEN/Break and sound visualization |
| [Akai MPC One G2](docs/devices/mpc-one-g2/README.en.md) | MPC OS, MIDI, projects and external VST2 SDK |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.en.md) | MIDI, projects, DOOM OS and SP-ETC |
| [Anbernic RG353V](docs/platforms/handheld-linux/rg353v.md) | Linux/Android, ALSA and microphone path |
| [TrimUI Brick / Brick Pro](docs/platforms/handheld-linux/trimui-brick-development.md) | SDKs, audio/MIDI architecture, apps, known failures and test plan |
| [MOTU M2](docs/devices/motu-m2/README.en.md) | USB audio and measurement layer |
| [monome norns](docs/ui/norns-patterns.md) | Lua, scripts and UI patterns |

## Open components and donors

[Complete licence map](docs/software-examples/licensing-and-donors.en.md)

| Reuse | Projects | Terms |
| --- | --- | --- |
| **Permissive** | Handkit, ECHOFIELD, Pocket Synth, iPlug2, VSTGUI, LVGL, Dear ImGui, Nuklear, audio/ui, SAF core, vcv-panel-gen | primary donor pool; retain notices and inspect dependencies |
| **Copyleft** | BrickWorld, TrackWerk, SP4T, dn2_firmware_explore, digiemu, Rhythmer OS | GPL-compatible products only |
| **Conditional** | PolyBrik, JUCE modules, VCV Rack code, AriaModules | mixed or component-specific terms; inspect the licence map |
| **Reference only** | GrainBrick, EUCLIDTRACK, M8Tape, brickio/TrimUI Resources, VCV graphics, Faceplate | closed code or unverified licence; do not copy implementation |

> [!IMPORTANT]
> Source availability is not permission to copy. Inspect the LICENSE at a pinned commit, file headers, dependencies, fonts, samples and assets.

## Research queue

| ID | Evidence | Progress | Next action |
| --- | --- | --- | --- |
| `MIC-RG353V-001` | source-backed path + external report | Needs validation | [WAV/quality and reboot test](docs/platforms/handheld-linux/mic-validation.md) |
| `MPC-G2-VST` | documented SDK; no G2 result | Open | [build, scan and load test](docs/devices/mpc-one-g2/plugin-development.md) |
| `SOURCE-LICENSES` | per-source review | Ongoing | inspect LICENSE/NOTICE before import |
| `TRIMUI-AUDIO-001` | docs + issues; no local device result | Needs validation | [USB/MIDI/latency/stability matrix](docs/platforms/handheld-linux/trimui-brick-development.md) |

Evidence: **Documented · External report · Locally verified · Device verified · Hypothesis**  
Progress: **Open · Needs validation · Confirmed · Rejected · Closed · Ongoing**

<details>
<summary><strong>Using the knowledge base</strong></summary>

- Start with the [knowledge map](#knowledge-map), then open a device or platform profile.
- Check Evidence, firmware/OS and primary-source cards.
- Do not transfer a result to a neighbouring model without a separate test.

[Agent rules](AGENTS.md)

</details>

<details>
<summary><strong>Adding material</strong></summary>

One URL means one source card. Record date, verification method, version and licence. Add each new card to its section index and monitoring.

[Contribution workflow](CONTRIBUTING.md) · [Template](templates/source.md)

</details>

<details>
<summary><strong>Quarterly monitoring</strong></summary>

Software and documentation are checked on 17 February, May, August and November: repositories, releases/tags, LICENSE, README, CHANGELOG, manuals, firmware/download pages and project sites.

Monitoring reports changes but does not install software or update knowledge automatically.

[Monitoring details](maintenance/README.en.md)

</details>
