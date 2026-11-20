# Music-software examples by platform

[RU](README.md) | [EN](README.en.md)

This section answers a practical question: **which music applications, plug-ins, scripts and experimental system layers already exist for different runtime platforms, and what can be learned from them**. It is not a ranking and does not imply compatibility with a neighbouring device.

The primary code-reuse filter is [licences and donor suitability](licensing-and-donors.en.md). Consider permissive projects first, then copyleft/conditional sources; closed projects remain reference-only.

## Matrix

| Platform / runtime | Examples in this base | Type | What to study | Boundary |
| --- | --- | --- | --- | --- |
| Windows, macOS, Linux; plug-in hosts | [JUCE](../../sources/ui/juce-framework--juce.md), [iPlug2](../../sources/ui/iplug2--iplug2.md), [VSTGUI](../../sources/ui/steinbergmedia--vstgui.md) | frameworks, UI toolkit and examples | project structure, DSP/UI separation, plug-in formats, host integration | an example is not a finished product or proof that every format is supported |
| Native iOS / macOS | [AudioKitUI](../../sources/ui/audiokit--audiokit-ui.md), [AudioKit Controls](../../sources/ui/audiokit--controls.md) | SwiftUI controls and visualisation components | touch, accessibility, native state/data flow | components, not a universal desktop or firmware UI |
| Browser / Web Audio | [audio/ui](../../sources/ui/cutoff--audio-ui.md), [webaudio-controls](../../sources/ui/g200kg--webaudio-controls.md), [WAM API](../../sources/ui/webaudiomodules--api.md) | controls, components and module API | accessible parameters, Web Components, browser plug-in model | browser timing, permissions and audio lifecycle differ from native |
| Firmware emulation | [digiemu](../devices/digitone-ii/emulation.en.md) | emulator, headless checker and reverse-engineering tools | firmware CI, timing, audio/MIDI/storage gates and evidence labels | tested targets are mk1/Models; Digitone II is unconfirmed |
| MPC Sample | [Rhythmer OS](../devices/mpc-sample/README.en.md), [Melodee](../../sources/devices/akai/keremimo--melodee-sample.md), [SampQOL OS](../../sources/devices/akai/snarebes--sampqol-os.md), [MiniMod](../../sources/devices/akai/ioma8--mpc-minimod.md) | grooveboxes, SD-card mods and research tooling | plug-in hosting, sampling/looper, hardware UI, project safety and format/device probes | exact firmware; different B/D/A licences; no physical testing |
| MPC Standalone | [MPC Plugin Builder SDK](../devices/mpc-one-g2/plugin-development.md) | external instrument/effect examples and packaging | ARM DSP, parameter/state model, JSON UI, Q-Links | MPC One G2 still needs a dedicated hardware test |
| monome norns | [studies and UI library](../ui/norns-patterns.md) | Lua scripts and device-native UI patterns | encoders, keys, redraw loop, small display | norns patterns are useful references, not drop-in ports |
| Roland SP-404MKII | [DOOM OS, SP-ETC](../devices/sp-404mkii/alternative-firmware.md) and [404tui](../devices/sp-404mkii/404tui.md) | OS layers, USB/project tools and UI | reverse engineering, offline model, generators and replay | community layer; pin firmware, back up and validate writes |
| Handheld Linux / KNULLI / ArkOS | [BrickWorld, GrainBrick 2.0, R36S tools and 404tui/sp404h](../platforms/handheld-linux/r36s-open-music.md) | beta apps, ports and open instruments | SDL/ALSA, core/platform split, controls, 640×480 and deployment | model, image, ABI and input/audio/USB need validation |

## Using the examples

1. Select the **target platform and input method** before selecting an example.
2. Distinguish a finished application from a framework, SDK example or firmware experiment.
3. Reuse an architectural pattern, not an unverified compatibility claim.
4. Check the exact LICENSE/NOTICE before copying code or assets; a source card grants no permission by itself.
5. For hardware targets, record model, OS/firmware, architecture, build, audio route and observed result.

## BrickWorld

[BrickWorld](../../sources/platforms/handheld-linux/brickworld--github.md) is a separate GPL-3.0 suite for the original TrimUI Brick and KNULLI, not a continuation of GrainBrick. As of 18 November 2026 it publishes BrickSampler 2.0.0, BrickLooper 1.5.0, BrickTape 1.1.0, BrickFX 1.0.0 and BrickAmbientFX 1.0.0; BrickCompanion is only announced.

It is a particularly useful implementation set: Python/Pygame/NumPy provide the UI and control layer, while native C/ALSA engines handle real-time audio. The sources include USB clock-drift correction, MIDI, built-in-mic/USB capture, project/state handling and desktop test paths. Claimed latency and hardware results remain “documented”, not independently tested.

## GrainBrick 2.0

As of 18 November 2026, the current published release is [GrainBrick Beta 2.0, tag v2.0.0-beta.2](../../sources/platforms/handheld-linux/grainbrick--2.0-release.md), published on 17 November. Its release notes describe LIVE MODE, RHYTHM, expanded ORBIX, two wavetable oscillators, global tempo, MIDI Learn/Clock/transport and experimental BLE MIDI.

The exact tested devices listed for this beta are the original TrimUI Brick and Anbernic RG40XXV, both running KNULLI. Other handhelds may work but are not validated for this exact Beta 2.0 release. The application is free to download, but its original application code is not currently open source.

## 404tui

[404tui](../devices/sp-404mkii/404tui.md) is a GPL Go application and reference: one core for terminal/browser/R36S, simulator/offline model and audio+event replay. Code reuse requires GPL compatibility; patterns may be reimplemented independently.

## R36S open instruments

[RHYTHM](../../sources/platforms/handheld-linux/r36s--rhythm.md), ECHOFIELD and two Pocket Synth projects extend the handheld examples with actual small-Linux source code. Their value is not a claim that they work on every R36S: it is the documented donor techniques — core/platform separation, desktop/headless tests, SDL2/ALSA diagnostics, cross compilation and a device-specific MIDI bridge. The [R36S section](../platforms/handheld-linux/r36s-open-music.md) records the evidence boundaries.

## Updates

The GitHub repositories in this matrix are covered by [quarterly monitoring](../../maintenance/README.en.md). For GrainBrick it compares the default-branch commit, latest release, latest tag and key files; a new version raises a signal for manual review of the source card and this matrix. Monitoring neither installs releases nor establishes compatibility.

