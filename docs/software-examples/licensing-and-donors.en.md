# Licences and donor suitability

Checked: 20 November 2026. This is an engineering classification, not legal advice. Before copying code, inspect the LICENSE at the exact commit/tag, per-file headers, dependencies, fonts, samples and assets.

## Classes

| Class | Meaning |
| --- | --- |
| A — permissive donor | Code can usually be incorporated and modified in open-source or proprietary products when required notices are preserved |
| B — copyleft donor | Code may be reused only in a compatible copyleft project with source-distribution obligations fulfilled |
| C — conditional / mixed | Components use different licences or require a choice between open and commercial terms |
| D — reference only | Closed code or unverified licensing; study ideas and behaviour, but do not copy the implementation |

## Candidates

| Project | Verified licence | Class | Useful donor material | Main obligation / risk |
| --- | --- | --- | --- | --- |
| MPC Plugin Builder SDK | MIT at commit a5949cf6fe2c | A | official C++ framework, DSP blocks, host simulator, UI schemas, tools, examples and agent skills | retain MIT notice; audit borrowed DSP/content/assets; MPC One G2 remains unverified |
| MiniMod | MIT at commit 0a29d662de80 | A | Rust device-mod patterns, tests, hypotheses, project converter and format/device probes | audit bundled WAV/project fixtures, dependencies and SDK separately |
| Melodee | AGPL-3.0-only at commit f11466589c7d | B | full groovebox architecture, plug-in hosting, UI, sequencing, sampling and tests | distributed derivatives/network use must comply with AGPL; fonts, boot graphics, plug-ins and submodule have separate terms |
| SampQOL OS | custom freeware, all rights reserved | D | behaviour, hardware-control mapping, recovery and project-safety reference | no redistribution or mirroring; private study/modification only without written permission |
| ECHOFIELD | MIT | A | C/SDL2/ALSA granulator, diagnostics and handheld deployment | retain copyright and MIT notice; follow font licences separately |
| Pocket Synth | MIT in repository metadata | A | C++/SDL2 synth and small-screen controls | verify the exact LICENSE and file headers at a pinned commit |
| LVGL | MIT | A | embedded widgets, rendering and input abstraction | retain MIT notice; inspect bundled examples/assets |
| Dear ImGui | MIT | A | immediate-mode engineering UI and diagnostics | retain MIT notice |
| Nuklear | choice of MIT or Public Domain | A | single-header immediate-mode UI for constrained C projects | prefer the explicit MIT path and retain its notice |
| audio/ui (Ouest Labs) | MIT | A | accessible web-audio controls | retain MIT notice; inspect package dependencies |
| AudioKit Controls | MIT | A | SwiftUI knobs, sliders and pads | retain MIT notice; check Swift/package compatibility |
| iPlug2 | permissive zlib-like terms; WebView portion MIT | A | cross-platform plug-in/app framework and examples | do not misrepresent origin, mark altered sources and retain notice; inspect third-party libraries |
| VSTGUI | BSD-style three-clause terms | A | plug-in GUI toolkit | retain notices/disclaimer and do not use Steinberg for endorsement |
| BrickWorld suite | GPL-3.0 | B | Python/Pygame UI, native C/ALSA engines, USB drift correction, MIDI and project state | derived distribution must remain GPL-compatible and provide corresponding source/notices |
| 404tui | GPL-3.0-or-later | B | Go USB/project stack, simulator, generators, terminal/web/handheld UI and replay | GPL-compatible reuse; audit SparkyMK2, Go dependencies and assets |
| TrackWerk | GPL-3.0-or-later in README | B | multitrack workflow and handheld/Android architecture | verify LICENSE before copying; derived distribution must comply with GPL |
| JUCE examples | ISC | A for examples | individual educational examples | do not extend this permission to JUCE modules |
| JUCE modules | AGPLv3 or commercial JUCE licence | C | full desktop/mobile/plug-in framework | AGPL only fits a compatible open-source scenario; otherwise obtain a commercial licence |
| Handkit | MIT at commit 75d0e6825005f86356afb581b178b69d17173098 | A | SDL3 handheld SDK, reproducible toolchain, controls and packaging | inspect Conan/SDL/toolchain dependency licences and target support |
| TortOS Installer | GPL-3.0-or-later; versions through 2.0.0 were MIT | B | installer/update workflow and SD-card safety | do not extend the installer licence to the OS and its Buildroot packages |
| PolyBrik | mixed: Tracker CE terms, proprietary synth/DSP archives, Apache presets and separate sample/dependency licences | C | platform layer, UI adaptation and patch isolation | whole-product clone restrictions; select components only after a per-file audit |
| EUCLIDTRACK | no root LICENSE found | D | button-first synth UI, scenes/macros/modulation patterns | do not copy code or assets without explicit terms |
| M8Tape | no root LICENSE found | D | multichannel-capture architecture and test cases | design reference only; device capture is not yet confirmed |
| TrimUI Brick Resources / brickio | no root LICENSE found | D | audio/MIDI enumeration, performance logging and hardware integration | promising reference, not a donor until rights are clear |
| trimui-fixes | no root LICENSE found | D | small reproducible USB-routing workaround | use the idea/diagnostics; do not copy code without permission |
| GrainBrick application | original code is closed | D | product ideas, interaction and test cases | do not copy implementation; bundled third-party source does not open GrainBrick's own code |

## Agent decision rule

1. Search class A first and inspect the exact LICENSE at a pinned commit.
2. If only class B code fits, stop and verify whole-product licence compatibility.
3. For class C, separate permissive examples from framework modules and commercial terms.
4. For class D, use public specifications, observable behaviour and an independent implementation only.
5. Never assume screenshots, manuals, samples, fonts or presets are covered by the source-code licence.

## Monitoring

Quarterly monitoring detects repository commit, release/tag, LICENSE and key README/CHANGELOG changes. A donor class is then reviewed manually; automation never makes licensing decisions.


## Modular UI, spatial audio and agent skills

| Project | Class | Practical decision |
| --- | --- | --- |
| Spatial Audio Framework core / SOFA reader | Permissive (ISC) | strong DSP donor; audit optional GPL modules and performance libraries separately |
| vcv-panel-gen / Eurorack Panel Designer | Permissive (MIT) | tooling and spec-driven layout donors; audit bundled assets/fonts separately |
| audio/ui skills | Permissive (MIT) | guidance may be studied and adapted, but APIs and commands must be version-checked |
| SP4T | Copyleft (GPL-3.0-only) | architecture is useful as reference; code reuse only in a GPL-compatible product |
| VCV Rack code | Conditional | GPLv3-or-later plus Non-Commercial Plugin License Exception and separate commercial policy |
| VCV Component Library graphics | Reference / non-commercial | CC BY-NC 4.0; do not ship commercially without separate permission |
| AriaModules | Mixed | GPL-3.0 code, while graphics/fonts carry separate CC/OFL/custom terms |
| Faceplate | Reference only | primary repository unavailable and marketplace terms conflict; no reuse before a new audit |


## Digitone firmware research

| Project | Licence | Class | Decision |
| --- | --- | --- | --- |
| dn2_firmware_explore / dnfw | AGPL-3.0-or-later | B — copyleft | strong reference/toolchain donor for an open AGPL-compatible project; do not copy code into a closed product |

Reusable design-level ideas include expected-byte guards, a generated mod matrix, CLI/browser byte parity, layered emulator/hardware evidence and a recovery-first workflow. Elektron firmware and patched images are not archived.


## Overtone and the Digitone modding skill

| Project | Licence | Class | Decision |
| --- | --- | --- | --- |
| Overtone 1.6 | AGPL-3.0-or-later | B — copyleft | use as reference or in an AGPL-compatible product; do not copy Elektron firmware/artifacts |
| digitone-2-modding-skill | MIT core + GPL-2.0 derived files | C — mixed | audit instructions/tools per file; do not treat GPL-derived emulator material as MIT |


## Elektron emulation

| Project | Licence | Class | Decision |
| --- | --- | --- | --- |
| digiemu | GPL-2.0-or-later; vendored Unicorn/QEMU patches require separate accounting | B — copyleft | strong firmware-CI, ColdFire/SHARC, timing and evidence-model reference; code only for GPL-compatible products, never copy Elektron firmware |


## MPC Sample

| Project | Licence | Class | Decision |
| --- | --- | --- | --- |
| Rhythmer OS 0.2.0 | root AGPL-3.0 with AGPL/GPL/MIT/OFL and asset-specific terms | C — mixed/copyleft | strong architecture, UI and research reference; reuse only a selected component after SPDX, source-pin, dependency and asset audit; AGPL/GPL code is not a closed-product donor |
