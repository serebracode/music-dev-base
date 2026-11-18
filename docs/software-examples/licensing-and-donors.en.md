# Licences and donor suitability

Checked: 18 November 2026. This is an engineering classification, not legal advice. Before copying code, inspect the LICENSE at the exact commit/tag, per-file headers, dependencies, fonts, samples and assets.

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
| TrackWerk | GPL-3.0-or-later in README | B | multitrack workflow and handheld/Android architecture | verify LICENSE before copying; derived distribution must comply with GPL |
| JUCE examples | ISC | A for examples | individual educational examples | do not extend this permission to JUCE modules |
| JUCE modules | AGPLv3 or commercial JUCE licence | C | full desktop/mobile/plug-in framework | AGPL only fits a compatible open-source scenario; otherwise obtain a commercial licence |
| GrainBrick application | original code is closed | D | product ideas, interaction and test cases | do not copy implementation; bundled third-party source does not open GrainBrick's own code |

## Agent decision rule

1. Search class A first and inspect the exact LICENSE at a pinned commit.
2. If only class B code fits, stop and verify whole-product licence compatibility.
3. For class C, separate permissive examples from framework modules and commercial terms.
4. For class D, use public specifications, observable behaviour and an independent implementation only.
5. Never assume screenshots, manuals, samples, fonts or presets are covered by the source-code licence.

## Monitoring

Quarterly monitoring detects repository commit, release/tag, LICENSE and key README/CHANGELOG changes. A donor class is then reviewed manually; automation never makes licensing decisions.
