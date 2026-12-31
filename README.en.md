# music-dev-base

[Русский](README.md) · [English](README.en.md)  
**Curator:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

A technical knowledge base for DSP, MIDI, plug-ins, interfaces and programmable music hardware.

[Knowledge](#knowledge-map) · [Hardware](#hardware-and-runtimes) · [Software](#software-catalogue) · [Donors](#open-components-and-donors) · [Research](#research-queue) · [Sources](sources/README.en.md) · [Monitoring](maintenance/README.en.md)

<!-- BEGIN GENERATED STATUS -->
> **Updated 31 December 2026.** Added MPC UI references: Skin Studio, screen artwork and Q-Links. Quarterly monitoring covers **198 external sources**.
<!-- END GENERATED STATUS -->

## Knowledge map

<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Spectrogram_of_close_front_unrounded_vowel_(IPA_i).png"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Spectrogram_of_close_front_unrounded_vowel_%28IPA_i%29.png/960px-Spectrogram_of_close_front_unrounded_vowel_%28IPA_i%29.png" width="160" height="91" alt="Spectrogram of the vowel [i]"></a></td><td valign="top"><strong><a href="docs/research/README.en.md">Research</a></strong><br>Timbre, perception, language, audio models and datasets.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Waveforms.png"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Waveforms.png/960px-Waveforms.png" width="160" height="119" alt="Waveforms: sine, square, triangle, sawtooth"></a></td><td valign="top"><strong><a href="sources/dsp/README.en.md">Audio &amp; DSP</a></strong><br>Synthesis, sampling, effects and audio I/O.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Midi_ports_and_cable.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/0/02/Midi_ports_and_cable.jpg" width="160" height="110" alt="MIDI ports and a DIN cable"></a></td><td valign="top"><strong><a href="sources/midi-sysex/README.en.md">MIDI / SysEx</a></strong><br>Protocols, messages and parameter exchange.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://github.com/juce-framework/JUCE#readme"><img src="https://assets.juce.com/juce/JUCE_banner_github.png" width="160" height="62" alt="JUCE logo: coloured wheel and wordmark"></a></td><td valign="top"><strong><a href="sources/audio-frameworks/README.en.md">Frameworks</a></strong><br>Plug-in APIs, app frameworks and audio backends.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td><td valign="top"><strong><a href="docs/devices/README.en.md">Hardware</a></strong><br>Firmware, specifications and protocols.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://rocknix.org/devices/anbernic/rg353pmvvs/"><img src="https://rocknix.org/_inc/images/devices/anbernic-rg353.png" width="160" height="81" alt="Anbernic RG353V in the centre with the RG353PS and RG353M"></a></td><td valign="top"><strong><a href="docs/platforms/handheld-linux/README.en.md">Platforms</a></strong><br>OS, runtime, ARM64 and ALSA/SDL.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://github.com/ocornut/imgui#readme"><img src="https://user-images.githubusercontent.com/8225057/190203358-6988b846-0686-480e-8663-1311fbd18abd.jpg" width="160" height="91" alt="Dear ImGui demo window over a game scene"></a></td><td valign="top"><strong><a href="docs/ui/README.en.md">Interfaces</a></strong><br>Desktop, touch, web, firmware and modular UI.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://agentskills.io/"><img src="https://agentskills.io/mintlify-assets/_mintlify/favicons/agent-skills/YI_e806pMNwgtBx4/_generated/favicon/android-chrome-192x192.png" width="120" height="120" alt="Agent Skills standard icon"></a></td><td valign="top"><strong><a href="docs/agent-skills/README.en.md">Agent skills</a></strong><br>Software, Web Audio and interface-development skills.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://github.com/moahbeatlab/404tui#readme"><img src="https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/pc-pads.png" width="160" height="91" alt="404tui pads interface"></a></td><td valign="top"><strong><a href="docs/software-examples/README.en.md">Software</a></strong><br>Applications, examples and licensing.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>

## Hardware and runtimes

<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-hero-600x337.avif" width="160" height="91" alt="Elektron Digitone II"></a></td><td valign="top"><strong><a href="docs/devices/digitone-ii/README.en.md">Elektron Digitone II</a></strong><br>Manuals, MIDI/SysEx, tools and firmware research.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-sample/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F86d60514dd804e7f85c5c03a7c03aed1?format=webp" width="160" height="91" alt="Akai MPC Sample from above"></a></td><td valign="top"><strong><a href="docs/devices/mpc-sample/README.en.md">Akai MPC Sample</a></strong><br>Rhythmer OS, Melodee, SampQOL OS, MiniMod, plug-in hosting and workflow/format research.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-one-g2/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F208c8c6116d14dee82ae199622f88981?format=webp&width=2000" width="160" height="91" alt="Akai MPC One G2"></a></td><td valign="top"><strong><a href="docs/devices/mpc-one-g2/README.en.md">Akai MPC One G2</a></strong><br>MPC OS, MIDI, projects and external VST2 SDK.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td><td valign="top"><strong><a href="docs/devices/sp-404mkii/README.en.md">Roland SP-404MKII</a></strong><br>MIDI, projects, DOOM OS, SP-ETC, 404tui and performance replay.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://rocknix.org/devices/anbernic/rg353pmvvs/"><img src="https://rocknix.org/_inc/images/devices/anbernic-rg353.png" width="160" height="81" alt="Anbernic RG353V in the centre with the RG353PS and RG353M"></a></td><td valign="top"><strong><a href="docs/platforms/handheld-linux/rg353v.md">Anbernic RG353V</a></strong><br>Linux/Android, ALSA and microphone path.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&width=800" width="120" height="120" alt="TrimUI Brick"></a></td><td valign="top"><strong><a href="docs/platforms/handheld-linux/trimui-brick-development.md">TrimUI Brick / Brick Pro</a></strong><br>SDKs, audio/MIDI architecture, apps, known failures and test plan.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://motu.com/en-us/products/m-series/"><img src="https://cdn-data.motu.com/django_prod/images/products/2020/01/M2.jpg.1800x1400_q85.jpg" width="155" height="120" alt="MOTU M2 audio interface"></a></td><td valign="top"><strong><a href="docs/devices/motu-m2/README.en.md">MOTU M2</a></strong><br>USB audio and measurement layer.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://monome.org/docs/norns/"><img src="https://monome.org/docs/norns/image/norns-grey.jpeg" width="160" height="107" alt="monome norns with a grid controller"></a></td><td valign="top"><strong><a href="docs/ui/norns-patterns.md">monome norns</a></strong><br>Lua, scripts and UI patterns.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>


## Software catalogue

<!-- BEGIN GENERATED SOFTWARE CATALOG -->
This index of software projects, operating systems, firmware, plug-in technologies, engines and scripts is generated from source-card metadata.

Each project is a full-width card: its left side is a verified teaser (screen, logo or photo) or a link to its visual source; its right side gives practical purpose, platform, reuse and the fact card. The repository does not store third-party images without explicit redistribution rights.

The coloured tag identifies the platform family. The adjacent label is a preliminary reuse category; check the source card for exact terms.

### Desktop, mobile, web and embedded UI

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://motu.com/en-us/products/m-series/"><img src="https://cdn-data.motu.com/django_prod/images/products/2020/01/M2.jpg.1800x1400_q85.jpg" width="154" height="120" alt="MOTU M2 audio interface"></a></td>
<td valign="top">
<strong><a href="sources/devices/motu-m2/official-software.md">MOTU M-Series software</a></strong><br>
driver, firmware, audio I/O<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20USB%20Audio-64748b?style=flat" alt="Windows, macOS, USB Audio">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/free-audio/clap#readme"><img src="https://raw.githubusercontent.com/free-audio/clap/main/artwork/clap-full-logo-black.png" width="114" height="120" alt="CLAP logo"></a></td>
<td valign="top">
<strong><a href="sources/audio-frameworks/clap.md">CLAP</a></strong><br>
plug-in API<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/juce-framework/JUCE"><img src="https://assets.juce.com/juce/JUCE_banner_github.png" width="160" height="61" alt="JUCE logo: coloured wheel and wordmark"></a></td>
<td valign="top">
<strong><a href="sources/ui/juce-framework--juce.md">JUCE</a></strong><br>
app/plug-in framework<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/desktop%2C%20mobile%2C%20plug--in%20hosts-64748b?style=flat" alt="desktop, mobile, plug-in hosts">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/iPlug2/iPlug2#readme"><img src="https://raw.githubusercontent.com/iPlug2/iPlug2/HEAD/Dependencies/IGraphics/NanoVG/example/screenshot-02.png" width="160" height="100" alt="iPlug2 example plug-in window"></a></td>
<td valign="top">
<strong><a href="sources/ui/iplug2--iplug2.md">iPlug2</a></strong><br>
app/plug-in framework<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/desktop%2C%20mobile%2C%20web-64748b?style=flat" alt="desktop, mobile, web">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/audio-frameworks/rtaudio.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/audio-frameworks/rtaudio.md">RtAudio</a></strong><br>
audio I/O API<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/steinbergmedia/vstgui#readme"><img src="https://raw.githubusercontent.com/steinbergmedia/vstgui/HEAD/vstgui/doxygen/screenshots/editVST3.png" width="160" height="113" alt="VSTGUI editor window"></a></td>
<td valign="top">
<strong><a href="sources/ui/steinbergmedia--vstgui.md">VSTGUI</a></strong><br>
plug-in UI toolkit<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/VST%2FAU%2FAAX%20hosts-64748b?style=flat" alt="VST/AU/AAX hosts">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/AudioKit/AudioKitUI"><img src="https://github.com/AudioKit/Cookbook/raw/main/Cookbook/Cookbook/Assets.xcassets/audiokit-icon.imageset/audiokit-icon.png" width="120" height="120" alt="AudioKit (AK) logo"></a></td>
<td valign="top">
<strong><a href="sources/ui/audiokit--audiokit-ui.md">AudioKitUI</a></strong><br>
audio UI/visualization<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/iOS%2C%20macOS-64748b?style=flat" alt="iOS, macOS">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/AudioKit/Controls#readme"><img src="https://raw.githubusercontent.com/AudioKit/Controls/HEAD/Sources/Controls/Controls.docc/Resources/demo.png" width="160" height="71" alt="AudioKit Controls demo: FIL, RES, PAN and VOL knobs, XY pad and keyboard"></a></td>
<td valign="top">
<strong><a href="sources/ui/audiokit--controls.md">AudioKit Controls</a></strong><br>
SwiftUI controls for music apps: knobs, sliders and an XY pad. Useful as an Apple-native reference, not as a general web kit.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/SwiftUI%20%2F%20Apple-64748b?style=flat" alt="SwiftUI / Apple">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/ui/cutoff--audio-ui.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/ui/cutoff--audio-ui.md">audio/ui</a></strong><br>
accessible audio controls<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/React%2C%20Vue%2C%20Svelte%2C%20Web-64748b?style=flat" alt="React, Vue, Svelte, Web">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/g200kg/webaudio-controls#readme"><img src="https://raw.githubusercontent.com/g200kg/webaudio-controls/HEAD/img/demo.png" width="160" height="76" alt="webaudio-controls demonstration"></a></td>
<td valign="top">
<strong><a href="sources/ui/g200kg--webaudio-controls.md">webaudio-controls</a></strong><br>
audio Web Components<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/browser-64748b?style=flat" alt="browser">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/webaudiomodules/api#readme"><img src="https://raw.githubusercontent.com/webaudiomodules/api/HEAD/docs/typedoc/assets/icons.png" width="140" height="120" alt="Web Audio Modules mark"></a></td>
<td valign="top">
<strong><a href="sources/ui/webaudiomodules--api.md">Web Audio Modules API</a></strong><br>
browser plug-in API<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Web%20Audio-64748b?style=flat" alt="Web Audio">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ocornut/imgui"><img src="https://user-images.githubusercontent.com/8225057/190203358-6988b846-0686-480e-8663-1311fbd18abd.jpg" width="160" height="89" alt="Dear ImGui demo window over a game scene"></a></td>
<td valign="top">
<strong><a href="sources/ui/ocornut--imgui.md">Dear ImGui</a></strong><br>
immediate-mode engineering UI<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/C%2B%2B%20desktop%2Ftools-64748b?style=flat" alt="C++ desktop/tools">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/Immediate-Mode-UI/Nuklear"><img src="https://cloud.githubusercontent.com/assets/8057201/13538243/b04acd4c-e249-11e5-8fd2-ad7744a5b446.png" width="160" height="107" alt="Nuklear demo interface with red panels"></a></td>
<td valign="top">
<strong><a href="sources/ui/immediate-mode-ui--nuklear.md">Nuklear</a></strong><br>
Minimal immediate-mode C UI with few dependencies. Fits tools, prototypes and constrained systems where predictable resource use matters.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/C%20%2F%20embedded%2Fdesktop-64748b?style=flat" alt="C / embedded/desktop">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/lvgl/lvgl#readme"><img src="https://raw.githubusercontent.com/lvgl/lvgl/HEAD/demos/keypad_encoder/screenshot1.png" width="160" height="96" alt="LVGL demo interface with sliders and a list"></a></td>
<td valign="top">
<strong><a href="sources/ui/lvgl--lvgl.md">LVGL</a></strong><br>
UI library for MCUs and constrained displays. Relevant to firmware interfaces: widgets, themes, memory control and small-screen rendering.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/MCU%20%2F%20embedded%20display-64748b?style=flat" alt="MCU / embedded display">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.qt.io/qt-for-mcus"><img src="https://www.qt.io/hubfs/Qt-for-MCUs-GUI-two-wheelers-music-black.png" width="160" height="96" alt="Music player demo built with Qt for MCUs"></a></td>
<td valign="top">
<strong><a href="sources/ui/qt--qt-for-mcus.md">Qt for MCUs</a></strong><br>
firmware UI framework<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/MCU%20%2F%20embedded%20display-64748b?style=flat" alt="MCU / embedded display">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://marketplace.juce.com/products/faceplate_ui_designer"><img src="https://api.juce.com/api/v1/images/69831d4b33e43537dc0e576a?v=0" width="120" height="120" alt="Faceplate logo"></a></td>
<td valign="top">
<strong><a href="sources/ui/faceplate--github-unavailable.md">Faceplate</a></strong><br>
visual audio-plugin UI designer<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/JUCE%20WebView%20%2F%20desktop-64748b?style=flat" alt="JUCE WebView / desktop">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/devices/elektron/drive--tracker-16-beta.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--tracker-16-beta.md">Tracker 16 beta</a></strong><br>
Note Grid tracker/sequencer (closed beta reference)<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/macOS%20Apple%20Silicon%20%2F%20Bitwig%20Studio%206.1%E2%80%936.1.5-64748b?style=flat" alt="macOS Apple Silicon / Bitwig Studio 6.1–6.1.5">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.8bitcn.com/"><img src="https://raw.githubusercontent.com/TheOrcDev/8bitcn-ui/main/public/og.png" width="160" alt="8bitcn/ui retro components"></a></td>
<td valign="top">
<strong><a href="sources/ui/theorcdev--8bitcn-ui.md">8bitcn/ui</a></strong><br>
Copy-paste components and blocks: pixel typography, buttons, panels, tabs, sliders, charts, bars, menus and an agent guide. The code targets web/React; for TrimUI, port the visual grammar into a native implementation rather than shipping the React runtime.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/Web%2FReact%2Fshadcn%3B%20adaptable%20to%20SDL%2FLVGL%2Fanother%20native%20UI%20layer%20on%20TrimUI-64748b?style=flat" alt="Web/React/shadcn; adaptable to SDL/LVGL/another native UI layer on TrimUI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://opengame.io/gui"><img src="https://opengame.io/gui" width="160" alt="OpenGame Game UI Database"></a></td>
<td valign="top">
<strong><a href="sources/ui/opengamehq--game-ui-database.md">OpenGame Game UI Database</a></strong><br>
15,112 screens in 1,574 complete sets, 29 screen types, and filters by style, genre, platform and era; includes an MCP server, CLI and read-only API. Useful for studying HUDs, menus, inventories, maps and screen compositions for music software.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web and embedded UI"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/Web%2FAPI%2FMCP%3B%20patterns%20can%20be%20adapted%20to%20SDL%2FLVGL%2Fnative%20UI%20on%20TrimUI-64748b?style=flat" alt="Web/API/MCP; patterns can be adapted to SDL/LVGL/native UI on TrimUI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Modular, spatial audio and panel tooling

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/nun4tak/sp4t-vcv-plugin#readme"><img src="https://raw.githubusercontent.com/nun4tak/sp4t-vcv-plugin/HEAD/doc/images/sp4t-modules-20261010.png" width="109" height="120" alt="SP4T modules for VCV Rack"></a></td>
<td valign="top">
<strong><a href="sources/ui/nun4tak--sp4t-repo.md">SP4T</a></strong><br>
Ambisonics modules/effects<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/VCV%20Rack-64748b?style=flat" alt="VCV Rack">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/leomccormack/Spatial_Audio_Framework#readme"><img src="https://raw.githubusercontent.com/leomccormack/Spatial_Audio_Framework/HEAD/saf.svg" width="160" height="77" alt="Spatial Audio Framework block diagram header"></a></td>
<td valign="top">
<strong><a href="sources/ui/spatial-audio-framework--repo.md">Spatial Audio Framework</a></strong><br>
spatial DSP engine<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/C%20%2F%20desktop%2Fembedded-64748b?style=flat" alt="C / desktop/embedded">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/AriaSalvatrice/AriaModules#readme"><img src="https://raw.githubusercontent.com/AriaSalvatrice/AriaModules/HEAD/doc/collection.jpg" width="160" height="75" alt="VCV Rack patch with Aria Salvatrice modules"></a></td>
<td valign="top">
<strong><a href="sources/ui/ariasalvatrice--aria-modules.md">AriaModules</a></strong><br>
synth/sequencer modules<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/VCV%20Rack-64748b?style=flat" alt="VCV Rack">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://vcvrack.com/"><img src="https://library.vcvrack.com/screenshots/200/SynthesisTechnology/E370.webp" width="160" height="75" alt="Synthesis Technology E370 module in VCV Rack"></a></td>
<td valign="top">
<strong><a href="sources/ui/vcvrack--license.md">VCV Rack</a></strong><br>
modular host/SDK<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://library.vcvrack.com/"><img src="https://library.vcvrack.com/screenshots/100/DeadAir/AudioCue.webp" width="152" height="120" alt="AUDIO CUE module panel from the VCV Component Library"></a></td>
<td valign="top">
<strong><a href="sources/ui/vcvrack--component-library.md">VCV Component Library</a></strong><br>
UI assets/components<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/VCV%20Rack%2FSVG-64748b?style=flat" alt="VCV Rack/SVG">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/gabriel-roth/vcv-panel-gen#readme"><img src="https://raw.githubusercontent.com/gabriel-roth/vcv-panel-gen/HEAD/tests/fixtures/robotboy/reference/Loooop.svg" width="160" height="106" alt="Generated Eurorack panels: LOGOLOOP"></a></td>
<td valign="top">
<strong><a href="sources/ui/gabriel-roth--vcv-panel-gen.md">vcv-panel-gen</a></strong><br>
panel generator<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/Web%2FSVG%2FVCV-64748b?style=flat" alt="Web/SVG/VCV">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ratpi-studio/Eurorack-Panel-Designer#readme"><img src="https://raw.githubusercontent.com/ratpi-studio/Eurorack-Panel-Designer/HEAD/public/images/og.png" width="160" height="84" alt="Eurorack Panel Designer intro card with knob placeholders"></a></td>
<td valign="top">
<strong><a href="sources/ui/ratpi--eurorack-panel-designer.md">Eurorack Panel Designer</a></strong><br>
panel generator<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio and panel tooling"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/Web%2FSVG-64748b?style=flat" alt="Web/SVG">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Elektron Digitone II and Digi

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-hero-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/official-digitone-ii-docs.md">Digitone II OS</a></strong><br>
official firmware/OS<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/angellinares/dn2_firmware_explore#readme"><img src="https://raw.githubusercontent.com/angellinares/dn2_firmware_explore/HEAD/docs/img/mod-logo-concept.png" width="160" height="80" alt="dnfw project pixel-art illustration"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/angellinares--dn2-firmware-explore.md">dn2_firmware_explore / dnfw</a></strong><br>
firmware toolchain/patcher<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.11%2B-64748b?style=flat" alt="Digitone II OS 1.11+">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/angellinares/dn2_firmware_explore#readme"><img src="https://raw.githubusercontent.com/angellinares/dn2_firmware_explore/HEAD/docs/img/wr-demo-player/hero-desktop.png" width="160" height="70" alt="dnfw documentation page: Waverider section"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/angellinares--dn2-firmware-explore-site.md">Digitone II Mods browser tools</a></strong><br>
local firmware utilities<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/browser-64748b?style=flat" alt="browser">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/complex-ping/overtone#readme"><img src="https://raw.githubusercontent.com/complex-ping/overtone/HEAD/docs/img/sophie-1.png" width="160" height="80" alt="Overtone synth page on the Digitone II screen"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/complex-ping--overtone.md">Overtone 1.6</a></strong><br>
custom firmware: synths, effects, sequencing<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.12-64748b?style=flat" alt="Digitone II OS 1.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/complex-ping/overtone#readme"><img src="https://raw.githubusercontent.com/complex-ping/overtone/HEAD/docs/img/md-1.png" width="160" height="80" alt="Overtone parameter page: PITCH, DEC, RMP, ADEC"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/complex-ping--overtone-site.md">Overtone Builder</a></strong><br>
local firmware builder<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/browser-64748b?style=flat" alt="browser">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/naturarum/dn2-cfw#readme"><img src="https://raw.githubusercontent.com/naturarum/dn2-cfw/HEAD/docs/images/patcher-0.3.0-done.png" width="160" height="117" alt="dn2-cfw patcher screen"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/naturarum--dn2-cfw.md">Digiwerk / dn2-cfw</a></strong><br>
custom firmware/DSP patches<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/nzimas/digirust#readme"><img src="https://raw.githubusercontent.com/nzimas/digirust/HEAD/web/assets/apps/vascular/artwork.jpg" width="160" height="78" alt="digirust node editor"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/nzimas--digirust.md">digirust</a></strong><br>
firmware research/patcher<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.12-64748b?style=flat" alt="Digitone II OS 1.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/elekloader/elekloader#readme"><img src="https://raw.githubusercontent.com/elekloader/elekloader/HEAD/docs/img/dn-modmenu-grid.png" width="160" height="80" alt="Elekloader menu with TABLES, SYNTH, DIED THO and NOTES tiles"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/elekloader--elekloader.md">Elekloader</a></strong><br>
mod loader/device cores<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digi%20devices%2C%20experimental%20DN2-64748b?style=flat" alt="Digi devices, experimental DN2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_(2017-01-19_14.12.52_by_Pete_Brown_@_Flickr_32038286460).jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_%282017-01-19_14.12.52_by_Pete_Brown_%40_Flickr_32038286460%29.jpg/960px-Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_%282017-01-19_14.12.52_by_Pete_Brown_%40_Flickr_32038286460%29.jpg" width="160" height="107" alt="Elektron Digitakt at the 2017 NAMM Show"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/elekloader--digiemu.md">digiemu</a></strong><br>
firmware emulator/headless checker<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/Digitakt%2FDigitone%20mk1%2C%20Models-64748b?style=flat" alt="Digitakt/Digitone mk1, Models">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ElekLabs/digikit#readme"><img src="https://raw.githubusercontent.com/ElekLabs/digikit/HEAD/docs/images/workbench-emulator-thumb.png" width="160" height="100" alt="digikit emulator window with a Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/eleklabs--digikit.md">ElekLabs/digikit</a></strong><br>
stock firmware emulator/UI capture<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.12-64748b?style=flat" alt="Digitone II OS 1.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/zooloo303/digi-roll#readme"><img src="https://raw.githubusercontent.com/zooloo303/digi-roll/HEAD/studio/screenshots/drum-steps-0.6.1.png" width="160" height="103" alt="digi-roll sequencer"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/zooloo303--digi-roll.md">digi-roll</a></strong><br>
pattern/SysEx research tools<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-machines-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/xrcstrecords--syxgrid-digitone-ii.md">SyxGrid Digitone II</a></strong><br>
project/preset/pattern editor<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Web%20MIDI%20%2F%20Digitone%20II-64748b?style=flat" alt="Web MIDI / Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/christofmuc/KnobKraft-orm#readme"><img src="https://raw.githubusercontent.com/christofmuc/KnobKraft-orm/HEAD/docs/youtube-screenshot.PNG" width="160" height="90" alt="KnobKraft Orm main window"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/christofmuc--knobkraft-orm.md">KnobKraft Orm</a></strong><br>
SysEx librarian<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/desktop%20%2F%20MIDI%20devices-64748b?style=flat" alt="desktop / MIDI devices">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-filters-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/prestonjames3--dn2-preset-manager.md">DN2 Preset Manager</a></strong><br>
preset librarian/editor<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/devices/elektron/d-huck--libdigitone.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/d-huck--libdigitone.md">libdigitone</a></strong><br>
SysEx parser/library<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Python%20%2F%20Digitone%20mk1-64748b?style=flat" alt="Python / Digitone mk1">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-fx-600x337.avif" width="160" height="90" alt="Digitone II screen showing the DIGI DELAY FX page"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/pencilresearch--midi.md">Pencil Research MIDI map</a></strong><br>
CC/NRPN data/tooling<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II%20%2F%20MIDI-64748b?style=flat" alt="Digitone II / MIDI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Digitakt_II.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Digitakt_II.jpg/960px-Digitakt_II.jpg" width="160" height="120" alt="Elektron Digitakt II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/armio--dn2-dt2-firmware-research.md">DN2/DT2 firmware research tools</a></strong><br>
firmware/USB/storage research<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Digitone%20II%2C%20Digitakt%20II-64748b?style=flat" alt="Digitone II, Digitakt II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-machines-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--digitone-ii-lxr02-engines.md">DN2 LXR-02 Engines v1.0</a></strong><br>
unofficial firmware: four drum machines<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/Digitone%20II%3B%20declared%20OS%201.10E%20base-64748b?style=flat" alt="Digitone II; declared OS 1.10E base">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-fx-600x337.avif" width="160" height="90" alt="Digitone II screen showing the DIGI DELAY FX page"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md">DN2 Song Mode Augmented</a></strong><br>
experimental firmware: Song Mode extensions<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II and Digi"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/Digitone%20II%3B%20declared%20OS%201.10E%20base-64748b?style=flat" alt="Digitone II; declared OS 1.10E base">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Roland SP-404MKII

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/official-sp-404mkii-docs.md">SP-404MKII System Program</a></strong><br>
official firmware<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/klangfeld-labs/doom-os#readme"><img src="https://raw.githubusercontent.com/klangfeld-labs/doom-os/HEAD/manual/img/doomos-ctrl-cheatsheet.png" width="160" height="90" alt="DOOM OS note editing screen"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/klangfeld-labs--doom-os.md">DOOM OS</a></strong><br>
custom OS: sequencer, instruments, automation<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/SP--404MKII%205.52%20base-64748b?style=flat" alt="SP-404MKII 5.52 base">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/tracelistener/SP-ETC#readme"><img src="https://raw.githubusercontent.com/tracelistener/SP-ETC/HEAD/manual/img/doomos-ctrl-cheatsheet.png" width="160" height="90" alt="SP-ETC main screen"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/tracelistener--sp-etc.md">SP-ETC</a></strong><br>
sound generator, synth kits, MIDI<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/SP--404MKII%20%2F%20DOOM%20OS-64748b?style=flat" alt="SP-404MKII / DOOM OS">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/danielmcc123/doom-os-midi-conductor#readme"><img src="https://raw.githubusercontent.com/danielmcc123/doom-os-midi-conductor/HEAD/images/ccmap-range.png" width="160" height="84" alt="MIDI Conductor CC MAP table"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/danielmcc123--doom-os-midi-conductor.md">MIDI Conductor</a></strong><br>
MIDI sequencer/controller firmware<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://freakierfirmware.com/sp-404mk2/"><img src="https://freakierfirmware.com/og/sp404.jpg" width="160" height="84" alt="Roland SP-404MKII running Side-Piece"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/freakier-firmware--side-piece.md">Side-Piece</a></strong><br>
effects/LFO/Euclidean firmware layer<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_4.jpg" width="160" height="90" alt="SP-404MKII pads close-up"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/littletools404--404busdriver.md">404busdriver</a></strong><br>
FX-bus Web MIDI controller<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/browser%20%2F%20SP--404MKII-64748b?style=flat" alt="browser / SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/pauldavisf/sp404-pattern-exporter#readme"><img src="https://raw.githubusercontent.com/pauldavisf/sp404-pattern-exporter/HEAD/docs/screenshots/interface-en.png" width="141" height="120" alt="SP404 Pattern Exporter interface"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/pauldavisf--sp404-pattern-exporter.md">SP404 Pattern Exporter</a></strong><br>
pattern/stem exporter<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%20%2F%20USB-64748b?style=flat" alt="Windows, macOS / USB">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/moahbeatlab/404tui#readme"><img src="https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/pc-pads.png" width="160" height="94" alt="404tui pads interface"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/moahbeatlab--404tui.md">404tui</a></strong><br>
project editor, sequencer, sampler tools, replay<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/desktop%2C%20browser%2C%20R36S%20%2F%20USB-64748b?style=flat" alt="desktop, browser, R36S / USB">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/sp404community--sp-404mk2-shortcuts.md">SP-404MK2 Shortcuts</a></strong><br>
manual parser/JSON/translation scripts<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Python%2FWeb-64748b?style=flat" alt="Python/Web">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/assets/images/products/gallery/sp-404mkii_angle_left_waveform_gal.jpg" width="126" height="120" alt="Roland SP-404MKII at an angle"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/mudb0y--tallfree.md">Tallfree</a></strong><br>
screen reader, hooks, engine/QEMU tools<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/iare-digital/open404#readme"><img src="https://raw.githubusercontent.com/iare-digital/open404/HEAD/docs/assets/social-preview.jpg" width="160" height="80" alt="open404 title art"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/iare-digital--open404.md">open404</a></strong><br>
USB protocol, backup and format toolkit<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/desktop%20%2F%20SP--404MKII-64748b?style=flat" alt="desktop / SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/nickpetty/dm-404#readme"><img src="https://raw.githubusercontent.com/nickpetty/dm-404/HEAD/frontend/Resources/icon.png" width="120" height="120" alt="dm-404 logo"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/nickpetty--dm-404.md">dm-404</a></strong><br>
firmware emulator and VST3 link<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/QEMU%2C%20desktop%2C%20DAW-64748b?style=flat" alt="QEMU, desktop, DAW">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/irpina/Sampson-Sample-Manager#readme"><img src="https://raw.githubusercontent.com/irpina/Sampson-Sample-Manager/HEAD/ui/sampsontransparent2.png" width="160" height="32" alt="Sampson Sample Manager interface"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/irpina--sampson-sample-manager.md">Sampson Sample Manager</a></strong><br>
sample manager/converter<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/desktop%20%2F%20SP--404MKII%2C%20MPC-64748b?style=flat" alt="desktop / SP-404MKII, MPC">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Akai MPC

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-one-g2/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F208c8c6116d14dee82ae199622f88981?format=webp&amp;width=2000" width="160" height="91" alt="Akai MPC One G2"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/official-mpc-one-g2-docs.md">MPC OS</a></strong><br>
official OS/firmware<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/MPC%20One%20G2%20and%20MPC%20standalone-64748b?style=flat" alt="MPC One G2 and MPC standalone">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/inmusic-software/mpc-plugin-builder-sdk#readme"><img src="https://raw.githubusercontent.com/inmusic-software/mpc-plugin-builder-sdk/HEAD/ui-kit/preview.png" width="160" height="102" alt="Plug-in interface from the MPC Plugin Builder SDK"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/inmusic-software--mpc-plugin-builder-sdk.md">MPC Plugin Builder SDK</a></strong><br>
instrument/effect SDK, host simulator and agent skills<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/MPC%20OS%2C%20ARM%2C%20desktop%20host-64748b?style=flat" alt="MPC OS, ARM, desktop host">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/keremimo/melodee-sample#readme"><img src="https://raw.githubusercontent.com/keremimo/melodee-sample/HEAD/docs/images/guide/screen.png" width="160" height="80" alt="Melodee: waveform window and the MPC Sample"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/keremimo--melodee-sample.md">Melodee</a></strong><br>
groovebox, sampler, synth/plug-in host and sequencer<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/MPC%20Sample%201.3.0.12-64748b?style=flat" alt="MPC Sample 1.3.0.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-sample/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F86d60514dd804e7f85c5c03a7c03aed1?format=webp" width="160" height="90" alt="Akai MPC Sample from above"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/snarebes--sampqol-os.md">SampQOL OS</a></strong><br>
SD-card OS/QOL mod, sampler/sequencer/mixer<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/MPC%20Sample%201.3.0.12-64748b?style=flat" alt="MPC Sample 1.3.0.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ioma8/mpc-minimod"><img src="https://img.youtube.com/vi/bnnkfryecPY/maxresdefault.jpg" width="160" height="90" alt="MPC Sample on a table showing the MiniMod AutoTrim screen"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/ioma8--mpc-minimod.md">MiniMod</a></strong><br>
Rust mod, DSP/sample utility and converter/research<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/MPC%20Sample-64748b?style=flat" alt="MPC Sample">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/jazzyrhythmer/mpc-sample-rhythmer-os#readme"><img src="https://raw.githubusercontent.com/jazzyrhythmer/mpc-sample-rhythmer-os/HEAD/assets/preview/your-first-groove-v4.jpg" width="160" height="90" alt="Rhythmer OS groove-creation screen"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md">Rhythmer OS</a></strong><br>
groovebox, synth/sampler engines, generative sequencing<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/MPC%20Sample-64748b?style=flat" alt="MPC Sample">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-one-g2/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F59e18b538c224434bd7aac3059d607db?format=webp" width="160" height="80" alt="Akai MPC One G2 with lit pads"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/fannon--mpc-one-g2-qfg-bitwig-controller.md">MPC One G2 Bitwig controller</a></strong><br>
DAW controller script<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Bitwig%20%2F%20JavaScript%20%2F%20MPC%20One%20G2-64748b?style=flat" alt="Bitwig / JavaScript / MPC One G2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/TheKikGen/MPC-LiveXplore"><img src="https://img.youtube.com/vi/Dc77jStsER8/0.jpg" width="160" height="120" alt="Akai MPC used as a Mac controller"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/thekikgen--mpc-livexplore.md">MPC-LiveXplore</a></strong><br>
firmware/Linux exploration utilities<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/MPC%20Live%2FX%2FForce%2FOne-64748b?style=flat" alt="MPC Live/X/Force/One">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/TheKikGen/MPCLiveXplore-libs"><img src="https://img.youtube.com/vi/Dc77jStsER8/0.jpg" width="160" height="120" alt="Akai MPC used as a Mac controller"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/thekikgen--mpclivexplore-libs.md">MPCLiveXplore-libs</a></strong><br>
MIDI/ALSA/LD_PRELOAD research tools<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/MPC%20standalone%20Linux-64748b?style=flat" alt="MPC standalone Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/liotier/AkaiMPC#readme"><img src="https://raw.githubusercontent.com/liotier/AkaiMPC/HEAD/AkaiMPCChordProgressionFinder/20250821%20MPC%20One%20on%20chair%20-%20web%20sized.jpg" width="153" height="120" alt="Akai MPC with lit pads"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/liotier--akaimpc.md">AkaiMPC</a></strong><br>
progression/project parser/generator<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/MPC%20family%20%2F%20Python-64748b?style=flat" alt="MPC family / Python">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kurtjcu/MPC-project-file-definitions#readme"><img src="https://raw.githubusercontent.com/kurtjcu/MPC-project-file-definitions/HEAD/resources/Drum%20track%20with%20automation.png" width="160" height="76" alt="MPC project timeline diagram"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/kurtjcu--mpc-project-file-definitions.md">MPC project definitions</a></strong><br>
XPJ format definitions/analysis<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/MPC%20OS%203.7%2B-64748b?style=flat" alt="MPC OS 3.7+">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Akai_MPC2000XL.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/39/Akai_MPC2000XL.jpg/960px-Akai_MPC2000XL.jpg" width="160" height="102" alt="Akai MPC2000XL with headphones"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/p3r7--mpc-tools.md">mpc-tools</a></strong><br>
CLI and Kaitai format tools<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/MPC2000XL%20formats-64748b?style=flat" alt="MPC2000XL formats">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:MPC_3000_Limited_Edition_(crop).jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/MPC_3000_Limited_Edition_%28crop%29.jpg/960px-MPC_3000_Limited_Edition_%28crop%29.jpg" width="125" height="120" alt="Akai MPC3000 Limited Edition"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/akai-preservation-society--open-akai-research.md">open-akai-research</a></strong><br>
ROM/storage/format research tools<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/vintage%20MPC%2FS--series-64748b?style=flat" alt="vintage MPC/S-series">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/open-mpc/mpc-vst-plugins/blob/main/docs/SKIN_STUDIO.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/open-mpc--mpc-vst-plugins.md">Open MPC Skin Studio</a></strong><br>
native screen skin editor, SVG and Q-Links<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/MPC%20touchscreen%20%2F%20desktop%20design%20editor-64748b?style=flat" alt="MPC touchscreen / desktop design editor">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Handheld Linux, Android and appliance OS

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Android_robot_head.png"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Android_robot_head.png/960px-Android_robot_head.png" width="160" height="90" alt="Android logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/android--audio-input.md">Android audio stack</a></strong><br>
OS/audio input API<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/Android%20handhelds-64748b?style=flat" alt="Android handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/christianhaitian/arkos#readme"><img src="https://raw.githubusercontent.com/christianhaitian/arkos/HEAD/pics/logo.png" width="160" height="120" alt="ArkOS boot splash on a handheld screen"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/arkos--repo.md">ArkOS</a></strong><br>
handheld Linux OS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/Anbernic%2FRK%20handhelds-64748b?style=flat" alt="Anbernic/RK handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/christianhaitian/dArkOS#readme"><img src="https://raw.githubusercontent.com/christianhaitian/dArkOS/HEAD/logos/unrotated/dArkos503.png" width="160" height="91" alt="dArkOS boot logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/darkos--build-rg353v.md">dArkOS</a></strong><br>
handheld Linux OS/build<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/RG353V-64748b?style=flat" alt="RG353V">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://rocknix.org/"><img src="https://raw.githubusercontent.com/ROCKNIX/distribution/next/distributions/ROCKNIX/logos/rocknix-logo.png" width="160" height="28" alt="ROCKNIX logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/rocknix--rg353.md">ROCKNIX</a></strong><br>
mainline-oriented handheld OS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/RG353%20family-64748b?style=flat" alt="RG353 family">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://knulli.org/"><img src="https://raw.githubusercontent.com/knulli-cfw/knulli.org/HEAD/docs/_inc/images/logo-knulli.png" width="134" height="120" alt="KNULLI dragonfly logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/knulli--supported-devices.md">KNULLI</a></strong><br>
handheld Linux OS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/TrimUI%2FAnbernic%20and%20others-64748b?style=flat" alt="TrimUI/Anbernic and others">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/LoveRetro/NextUI#readme"><img src="https://raw.githubusercontent.com/LoveRetro/NextUI/HEAD/github/logo_outline.png" width="120" height="120" alt="NextUI logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/nextui--issue-891-midi-as-dac.md">NextUI</a></strong><br>
handheld OS/runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/TrimUI%20devices-64748b?style=flat" alt="TrimUI devices">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/Zero-Labs-CFW/MinUI-Zero#readme"><img src="https://raw.githubusercontent.com/Zero-Labs-CFW/MinUI-Zero/HEAD/docs/img/brickpro-focus-boxart.png" width="160" height="120" alt="MinUI-Zero Recently Played menu"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/minui-zero--audio-latency.md">MinUI-Zero</a></strong><br>
handheld OS/runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/constrained%20handhelds-64748b?style=flat" alt="constrained handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/spruceUI/spruceOS#readme"><img src="https://github.com/user-attachments/assets/ee3ce8fa-87f2-455a-adf6-c071f7ce4e7a" width="120" height="120" alt="spruceOS logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/spruceos--issue-1616-audio-noise.md">spruceOS</a></strong><br>
handheld OS/runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20Pro-64748b?style=flat" alt="TrimUI Brick Pro">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ericreinsmidt/TortOS-Installer#readme"><img src="https://raw.githubusercontent.com/ericreinsmidt/TortOS-Installer/HEAD/ui/mark.svg" width="160" height="86" alt="TortOS logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/tortos--installer.md">TortOS / Installer</a></strong><br>
Buildroot OS and installer<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/bomba5/turborelic-public"><img src="https://raw.githubusercontent.com/bomba5/turborelic-public/HEAD/assets/images/screenshots/deck-streaming-menu.png" width="119" height="120" alt="TurboRelic poster: handheld showing the boot logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--turborelic-yocto.md">TurboRelic / Yocto</a></strong><br>
custom Linux distribution<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/RG353V-64748b?style=flat" alt="RG353V">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kek/nerves_system_rg40xxv#readme"><img src="https://raw.githubusercontent.com/kek/nerves_system_rg40xxv/HEAD/assets/bootlogo/bootlogo.png" width="160" height="35" alt="Nerves system logo: Linux, Erlang, Elixir and Nerves marks"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/nerves--rg40xxv.md">Nerves image</a></strong><br>
appliance Linux/BEAM runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/RG40XX%20V-64748b?style=flat" alt="RG40XX V">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/code-beans/handkit#readme"><img src="https://raw.githubusercontent.com/code-beans/handkit/HEAD/docs/images/demo-gles.png" width="160" height="120" alt="Handkit device demonstration"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/handkit--repo.md">Handkit</a></strong><br>
SDK/toolchain/packaging<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/Brick%20Pro%2FNextUI%2C%20ARM64-64748b?style=flat" alt="Brick Pro/NextUI, ARM64">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/brickworldhub/brickworldhub.github.io#readme"><img src="https://raw.githubusercontent.com/brickworldhub/brickworldhub.github.io/HEAD/trimui-brick-colours.jpg" width="160" height="120" alt="Three TrimUI Brick handhelds in different colours"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/brickworld--github.md">BrickWorld suite</a></strong><br>
BrickSampler, BrickLooper, BrickTape, BrickFX, BrickAmbientFX<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20KNULLI-64748b?style=flat" alt="TrimUI Brick / KNULLI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&amp;width=800" width="120" height="120" alt="TrimUI Brick"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/grainbrick--2.0-release.md">GrainBrick 2.0</a></strong><br>
granular sampler/synth/groovebox<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/TrimUI%20Brick%2C%20RG40XXV%20%2F%20KNULLI-64748b?style=flat" alt="TrimUI Brick, RG40XXV / KNULLI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/paiheulevrai/Choochootracker#readme"><img src="https://raw.githubusercontent.com/paiheulevrai/Choochootracker/HEAD/tracker/packaging/portmaster/screenshot.png" width="160" height="120" alt="ChooChooTracker screen"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/choochootracker--manual.md">ChooChooTracker</a></strong><br>
tracker/sampler/recorder<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/handheld%20Linux%20%2F%20SDL-64748b?style=flat" alt="handheld Linux / SDL">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/Philip-Bos/echofield-r36s#readme"><img src="https://raw.githubusercontent.com/Philip-Bos/echofield-r36s/HEAD/docs/img/screens/edit-sample.png" width="160" height="120" alt="ECHOFIELD sample-editing screen"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/echofield--readme.md">ECHOFIELD</a></strong><br>
granular sampler/effect<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/R36S%20%2F%20SDL2%2FALSA-64748b?style=flat" alt="R36S / SDL2/ALSA">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kidbee85-beep/TrackWerk#readme"><img src="https://raw.githubusercontent.com/kidbee85-beep/TrackWerk/HEAD/docs/site/assets/screens/scene-39.png" width="160" height="120" alt="TrackWerk screen"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trackwerk--readme.md">TrackWerk</a></strong><br>
multitrack workstation<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/KNULLI%2FAndroid%20targets-64748b?style=flat" alt="KNULLI/Android targets">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/FrostMiKu/pocket-synth#readme"><img src="https://raw.githubusercontent.com/FrostMiKu/pocket-synth/HEAD/docs/drums.png" width="160" height="120" alt="Pocket Synth sequencer"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/pocket-synth--readme.md">Pocket Synth</a></strong><br>
synthesizer<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/R36S%20%2F%20SDL2-64748b?style=flat" alt="R36S / SDL2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/boorch/euclidtrack-pak#readme"><img src="https://raw.githubusercontent.com/boorch/euclidtrack-pak/main/.github/screenshots/03.png" width="160" height="120" alt="EUCLIDTRACK sequencer"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/euclidtrack--repo.md">EUCLIDTRACK</a></strong><br>
synth/sequencer/groovebox<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20Pro-64748b?style=flat" alt="TrimUI Brick Pro">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/boorch/polybrik-public#readme"><img src="https://raw.githubusercontent.com/boorch/polybrik-public/HEAD/platforms/sdl/golden/config.png" width="160" height="96" alt="PolyBrik file browser"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/polybrik--repo.md">PolyBrik</a></strong><br>
tracker/synth/sample workstation<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/Brick%20Pro%20%2F%20NextUI-64748b?style=flat" alt="Brick Pro / NextUI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/platforms/handheld-linux/m8tape--repo.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/m8tape--repo.md">M8Tape</a></strong><br>
multichannel recorder<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/handheld%20Linux-64748b?style=flat" alt="handheld Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.reddit.com/r/trimui/comments/1xq2z3j/"><img src="https://i.ytimg.com/vi/3xFsfMdAo3o/maxresdefault.jpg" width="160" height="90" alt="Handheld showing the OZMA grid interface"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--ozma-groovebox.md">OZMA</a></strong><br>
pocket groovebox/sequencer<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/platforms/handheld-linux/reddit--retrohub-brick.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--retrohub-brick.md">RetroHub</a></strong><br>
launcher/toolbox<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/duyquang6/truepod#readme"><img src="https://raw.githubusercontent.com/duyquang6/truepod/HEAD/media/wifi-sync.jpg" width="90" height="120" alt="TruePOD screen with Wi-Fi sync"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--truepod-brick-pro-usb-dac.md">TruePOD</a></strong><br>
music player / USB DAC utility<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20Pro-64748b?style=flat" alt="TrimUI Brick Pro">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&amp;width=800" width="120" height="120" alt="TrimUI Brick"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trimui--resources.md">TrimUI Brick Resources / brickio</a></strong><br>
device integration/scripts<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&amp;width=800" width="120" height="120" alt="TrimUI Brick"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trimui-fixes--usb-dac.md">trimui-fixes</a></strong><br>
USB audio routing scripts<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Reference%20only-555555?style=flat" alt="Reference only"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/moahbeatlab/404tui#readme"><img src="https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/handheld-pads.png" width="160" height="120" alt="404tui handheld pad interface"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/moahbeatlab--404tui.md">404tui / sp404h</a></strong><br>
SP-404 editor/sequencer frontend<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS-64748b?style=flat" alt="R36S / ArkOS">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/archr-linux/Arch-R#readme"><img src="https://raw.githubusercontent.com/archr-linux/Arch-R/HEAD/distributions/ArchR/splash/splash-1080.png" width="160" height="90" alt="Arch R boot logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--arch-r.md">Arch R</a></strong><br>
OS and build tooling<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/R36S%20%2F%20Arch%20Linux%20ARM-64748b?style=flat" alt="R36S / Arch Linux ARM">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/lcdyk0517/arkos4clone#readme"><img src="https://raw.githubusercontent.com/lcdyk0517/arkos4clone/HEAD/rootfs/dArkOS/opt/kodi/share/kodi/addons/skin.estuary/resources/screenshot-01.jpg" width="160" height="90" alt="ArkOS4Clone launcher with a game grid"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--arkos4clone.md">ArkOS4Clone</a></strong><br>
DTB and porting tools<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/R36S%20clones%20%2F%20Linux-64748b?style=flat" alt="R36S clones / Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/southoz/dArkOSRE-R36#readme"><img src="https://raw.githubusercontent.com/southoz/dArkOSRE-R36/HEAD/files/ROOTFS/opt/kodi/share/kodi/addons/pvr.plutotv/resources/screenshots/screenshot-02.jpg" width="160" height="90" alt="dArkOSRE-R36 menu with the boot logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--darkosre.md">dArkOSRE-R36</a></strong><br>
firmware and revision matrix<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/R36S%20and%20clones-64748b?style=flat" alt="R36S and clones">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Preview not available"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md">PocketSynth (Harmonic Systems)</a></strong><br>
sample synthesizer and USB-MIDI bridge<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS%20%2F%20Godot%203.5-64748b?style=flat" alt="R36S / ArkOS / Godot 3.5">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/dov/r36s-programming#readme"><img src="https://raw.githubusercontent.com/dov/r36s-programming/HEAD/images/sdl-screenshot.png" width="160" height="120" alt="SDL example on R36S"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--programming.md">Programming the R36S</a></strong><br>
SDL2/ALSA tutorial and examples<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS--like%20Linux-64748b?style=flat" alt="R36S / ArkOS-like Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/willbearfruits/r36s-rhythm#readme"><img src="https://raw.githubusercontent.com/willbearfruits/r36s-rhythm/HEAD/docs/img/pattern.png" width="160" height="120" alt="RHYTHM pattern screen"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--rhythm.md">RHYTHM</a></strong><br>
drum machine and sampler<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS%20%2F%20Linux-64748b?style=flat" alt="R36S / ArkOS / Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ericreinsmidt/TortOS#readme"><img src="https://raw.githubusercontent.com/ericreinsmidt/TortOS/HEAD/res/readme/turtle.png" width="160" height="117" alt="TortOS logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/tortos--repo.md">TortOS</a></strong><br>
Minimal gaming Linux OS with Muse player; microSD boot<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Brick%20Hammer%20%2F%20GKD%20Pixel%202-64748b?style=flat" alt="TrimUI Brick / Brick Hammer / GKD Pixel 2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ericreinsmidt/plastron#readme"><img src="https://raw.githubusercontent.com/ericreinsmidt/plastron/HEAD/docs/plastron-card.png" width="160" height="80" alt="plastron logo: A minimal Linux for handhelds"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/plastron--repo.md">plastron</a></strong><br>
Buildroot Linux base: bootloader, kernel and hardware support for TortOS/ChaOS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Brick%20Hammer%20%2F%20GKD%20Pixel%202-64748b?style=flat" alt="TrimUI Brick / Brick Hammer / GKD Pixel 2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/SkyWalker541/ChaOS#readme"><img src="https://raw.githubusercontent.com/SkyWalker541/ChaOS/HEAD/res/logo/splash.png" width="160" height="120" alt="ChaOS logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/chaos--repo.md">ChaOS</a></strong><br>
TortOS-derived firmware with PortMaster, PICO-8 and additional gaming services<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Brick%20Hammer-64748b?style=flat" alt="TrimUI Brick / Brick Hammer">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/spruceUI/spruceOS#readme"><img src="https://raw.githubusercontent.com/spruceUI/spruceOS/HEAD/App/BootLogo/Imgs/GBA%20Health%20Safety%20720x480.png" width="160" height="107" alt="spruceOS boot screen with the health and safety warning"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/spruceos--repo.md">spruceOS</a></strong><br>
Python/PyUI frontend, services and apps running on oakMOSS base Linux<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%28via%20oakMOSS%29%20and%20other%20handhelds-64748b?style=flat" alt="TrimUI Brick (via oakMOSS) and other handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/spruceUI/oakMOSS#readme"><img src="https://raw.githubusercontent.com/spruceUI/oakMOSS/HEAD/assets/spruce-tree.png" width="69" height="120" alt="oakMOSS outline logo"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/oakmoss--repo.md">oakMOSS</a></strong><br>
Minimal bootable Linux base with kernel and drivers for spruceOS on Brick<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Mixed%20or%20conditional%20terms-555555?style=flat" alt="Mixed or conditional terms"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Allwinner%20A133P-64748b?style=flat" alt="TrimUI Brick / Allwinner A133P">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kimschultzdev/decks4all#readme"><img src="https://raw.githubusercontent.com/kimschultzdev/decks4all/HEAD/platform/icons/decks4all-1024.png" width="120" height="120" alt="decks4all icon with two turntables"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/kimschultzdev--decks4all.md">decks4all</a></strong><br>
C11/SDL2 DJ player for Linux handhelds and desktop: two decks, three-band waveforms, beat grids, MIDI learn and separate headphone cue. A small-screen UI and audio-engine reference.<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20open%20source-555555?style=flat" alt="Copyleft — open source"> <img src="https://img.shields.io/badge/R36%20Ultra%20%2F%20ROCKNIX%20%2F%20PortMaster%3B%20Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="R36 Ultra / ROCKNIX / PortMaster; Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/docs/screenshots/play.png"><img src="https://raw.githubusercontent.com/benwager/jammr/680cd83460d72fed947a81bf69d58f1b785e31fc/docs/screenshots/play.png" width="160" height="120" alt="Jammr Live Play screen"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/benwager--jammr.md">Jammr</a></strong><br>
Pocket jam instrument: synthesis, 10-lane overdub looper, button-first controls, WAV export.<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android and appliance OS"> <img src="https://img.shields.io/badge/Permissive%20licence-555555?style=flat" alt="Permissive licence"> <img src="https://img.shields.io/badge/PortMaster%20%2F%20Linux%20ARM64%20%2F%20640%C3%97480-64748b?style=flat" alt="PortMaster / Linux ARM64 / 640×480">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### monome norns

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://monome.org/docs/norns/"><img src="https://monome.org/docs/norns/image/norns-grey.jpeg" width="160" height="107" alt="monome norns with a grid controller"></a></td>
<td valign="top">
<strong><a href="sources/ui/monome--norns-studies.md">norns studies</a></strong><br>
Lua application examples<br>
<img src="https://img.shields.io/badge/norns-2563eb?style=flat" alt="monome norns"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/norns-64748b?style=flat" alt="norns">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://monome.org/docs/norns/reference/lib/ui"><img src="https://monome.org/docs/norns/image/norns-grey.jpeg" width="160" height="107" alt="monome norns with a grid controller"></a></td>
<td valign="top">
<strong><a href="sources/ui/monome--norns-ui.md">norns UI library</a></strong><br>
device-native UI toolkit<br>
<img src="https://img.shields.io/badge/norns-2563eb?style=flat" alt="monome norns"> <img src="https://img.shields.io/badge/Terms%20not%20classified-555555?style=flat" alt="Terms not classified"> <img src="https://img.shields.io/badge/norns%20%2F%20Lua-64748b?style=flat" alt="norns / Lua">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>
<!-- END GENERATED SOFTWARE CATALOG -->

## Open components and donors

[Complete licence map](docs/software-examples/licensing-and-donors.en.md)

| Reuse | Projects | Terms |
| --- | --- | --- |
| **Permissive** | MPC Plugin Builder SDK, MiniMod, Handkit, ECHOFIELD, Pocket Synth, iPlug2, VSTGUI, LVGL, Dear ImGui, Nuklear, audio/ui, SAF core, vcv-panel-gen | primary donor pool; retain notices and inspect dependencies |
| **Copyleft** | Melodee, BrickWorld, TrackWerk, SP4T, dn2_firmware_explore, digiemu, Rhythmer OS, 404tui | GPL-compatible products only |
| **Conditional** | PolyBrik, JUCE modules, VCV Rack code, AriaModules | mixed or component-specific terms; inspect the licence map |
| **Reference only** | SampQOL OS, GrainBrick, EUCLIDTRACK, M8Tape, brickio/TrimUI Resources, VCV graphics, Faceplate | closed code or unverified licence; do not copy implementation |

> [!IMPORTANT]
> Source availability is not permission to copy. Inspect the LICENSE at a pinned commit, file headers, dependencies, fonts, samples and assets.

## Research: Biodata Sonification / Biofeedback

Hardware paths, DSP, protocols and TrimUI Brick feasibility: [open research](docs/research/biodata-sonification/README.en.md).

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


