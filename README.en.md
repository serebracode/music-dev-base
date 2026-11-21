# music-dev-base

[Русский](README.md) · [English](README.en.md)  
**Owner and maintainer:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

A technical knowledge base for DSP, MIDI, plug-ins, interfaces and programmable music hardware.

[Knowledge](#knowledge-map) · [Hardware](#hardware-and-runtimes) · [Software](#software-catalogue) · [Donors](#open-components-and-donors) · [Research](#research-queue) · [Sources](sources/README.en.md) · [Monitoring](maintenance/README.en.md)

> [!NOTE]
<!-- BEGIN GENERATED STATUS -->
> **Updated 21 November 2026.** README now uses vertical cards: an original preview on the left, purpose and link on the right, plus coloured platform/reuse pills; Frond Grid patterns and DN2 Drive research remain recorded without third-party binaries or assets. Quarterly monitoring covers **161 external sources**.
<!-- END GENERATED STATUS -->

## Knowledge map

<table><tr><td width="176"><img src="assets/previews/desktop-ui.svg" width="160" alt="Research preview"></td><td><strong><a href="docs/research/README.en.md">Research</a></strong><br>Timbre, perception, language, audio models and datasets.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/desktop-ui.svg" width="160" alt="DSP preview"></td><td><strong><a href="sources/dsp/README.en.md">Audio &amp; DSP</a></strong><br>Synthesis, sampling, effects and audio I/O.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/timeline.svg" width="160" alt="MIDI preview"></td><td><strong><a href="sources/midi-sysex/README.en.md">MIDI / SysEx</a></strong><br>Protocols, messages and parameter exchange.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/desktop-ui.svg" width="160" alt="Framework preview"></td><td><strong><a href="sources/audio-frameworks/README.en.md">Frameworks</a></strong><br>Plug-in APIs, app frameworks and audio backends.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/device.svg" width="160" alt="Hardware preview"></td><td><strong><a href="docs/devices/README.en.md">Hardware</a></strong><br>Firmware, specifications and protocols.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/handheld.svg" width="160" alt="Platform preview"></td><td><strong><a href="docs/platforms/handheld-linux/README.en.md">Platforms</a></strong><br>OS, runtime, ARM64 and ALSA/SDL.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/desktop-ui.svg" width="160" alt="Interface preview"></td><td><strong><a href="docs/ui/README.en.md">Interfaces</a></strong><br>Desktop, touch, web, firmware and modular UI.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/network.svg" width="160" alt="Agent skills preview"></td><td><strong><a href="docs/agent-skills/README.en.md">Agent skills</a></strong><br>Software, Web Audio and interface-development skills.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/timeline.svg" width="160" alt="Software preview"></td><td><strong><a href="docs/software-examples/README.en.md">Software</a></strong><br>Applications, examples and licensing.</td></tr></table>

## Hardware and runtimes

<table><tr><td width="176"><img src="assets/previews/network.svg" width="160" alt="Digitone II preview"></td><td><strong><a href="docs/devices/digitone-ii/README.en.md">Elektron Digitone II</a></strong><br>Manuals, MIDI/SysEx, tools and firmware research.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/device.svg" width="160" alt="MPC Sample preview"></td><td><strong><a href="docs/devices/mpc-sample/README.en.md">Akai MPC Sample</a></strong><br>Rhythmer OS, Melodee, SampQOL OS, MiniMod, plug-in hosting and workflow/format research.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/device.svg" width="160" alt="MPC One G2 preview"></td><td><strong><a href="docs/devices/mpc-one-g2/README.en.md">Akai MPC One G2</a></strong><br>MPC OS, MIDI, projects and external VST2 SDK.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/device.svg" width="160" alt="SP-404MKII preview"></td><td><strong><a href="docs/devices/sp-404mkii/README.en.md">Roland SP-404MKII</a></strong><br>MIDI, projects, DOOM OS, SP-ETC, 404tui and performance replay.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/handheld.svg" width="160" alt="RG353V preview"></td><td><strong><a href="docs/platforms/handheld-linux/rg353v.md">Anbernic RG353V</a></strong><br>Linux/Android, ALSA and microphone path.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/handheld.svg" width="160" alt="TrimUI preview"></td><td><strong><a href="docs/platforms/handheld-linux/trimui-brick-development.md">TrimUI Brick / Brick Pro</a></strong><br>SDKs, audio/MIDI architecture, apps, known failures and test plan.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/device.svg" width="160" alt="MOTU M2 preview"></td><td><strong><a href="docs/devices/motu-m2/README.en.md">MOTU M2</a></strong><br>USB audio and measurement layer.</td></tr></table>
<table><tr><td width="176"><img src="assets/previews/device.svg" width="160" alt="norns preview"></td><td><strong><a href="docs/ui/norns-patterns.md">monome norns</a></strong><br>Lua, scripts and UI patterns.</td></tr></table>


## Software catalogue

<!-- BEGIN GENERATED SOFTWARE CATALOG -->
This index of software projects, operating systems, firmware, plug-in technologies, engines and scripts is generated from source-card metadata.

Each project is a separate card: an original semantic category preview is on the left; purpose, platform, reuse, and the canonical card are on the right.

**Pills:** the coloured pill identifies the platform family; the second is reuse: A permissive · B copyleft · C mixed/conditional · D reference only · ? not classified.

### Desktop, mobile, web and embedded UI

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/motu-m2/official-software.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/motu-m2/official-software.md">MOTU M-Series software</a></strong><br>
driver, firmware, audio I/O<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Windows, macOS, USB Audio</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/audio-frameworks/clap.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/audio-frameworks/clap.md">CLAP</a></strong><br>
plug-in API<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>Windows, macOS, Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/juce-framework--juce.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/juce-framework--juce.md">JUCE</a></strong><br>
app/plug-in framework<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>desktop, mobile, plug-in hosts</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/iplug2--iplug2.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/iplug2--iplug2.md">iPlug2</a></strong><br>
app/plug-in framework<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>desktop, mobile, web</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/audio-frameworks/rtaudio.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/audio-frameworks/rtaudio.md">RtAudio</a></strong><br>
audio I/O API<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Windows, macOS, Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/steinbergmedia--vstgui.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/steinbergmedia--vstgui.md">VSTGUI</a></strong><br>
plug-in UI toolkit<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>VST/AU/AAX hosts</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/audiokit--audiokit-ui.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/audiokit--audiokit-ui.md">AudioKitUI</a></strong><br>
audio UI/visualization<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>iOS, macOS</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/audiokit--controls.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/audiokit--controls.md">AudioKit Controls</a></strong><br>
knobs, sliders, pads<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>SwiftUI / Apple</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/cutoff--audio-ui.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/cutoff--audio-ui.md">audio/ui</a></strong><br>
accessible audio controls<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>React, Vue, Svelte, Web</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/g200kg--webaudio-controls.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/g200kg--webaudio-controls.md">webaudio-controls</a></strong><br>
audio Web Components<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>browser</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/webaudiomodules--api.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/webaudiomodules--api.md">Web Audio Modules API</a></strong><br>
browser plug-in API<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Web Audio</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/ocornut--imgui.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/ocornut--imgui.md">Dear ImGui</a></strong><br>
immediate-mode engineering UI<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>C++ desktop/tools</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/immediate-mode-ui--nuklear.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/immediate-mode-ui--nuklear.md">Nuklear</a></strong><br>
constrained immediate UI<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>C / embedded/desktop</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/lvgl--lvgl.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/lvgl--lvgl.md">LVGL</a></strong><br>
firmware UI toolkit<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>MCU / embedded display</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/qt--qt-for-mcus.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/qt--qt-for-mcus.md">Qt for MCUs</a></strong><br>
firmware UI framework<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>MCU / embedded display</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/faceplate--github-unavailable.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/faceplate--github-unavailable.md">Faceplate</a></strong><br>
visual audio-plugin UI designer<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>JUCE WebView / desktop</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/drive--tracker-16-beta.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--tracker-16-beta.md">Tracker 16 beta</a></strong><br>
Note Grid tracker/sequencer (closed beta reference)<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>macOS Apple Silicon / Bitwig Studio 6.1–6.1.5</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/frond-grid.md"><img src="assets/previews/desktop-ui.svg" width="160" alt="Desktop, mobile, web and embedded UI preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/frond-grid.md">Frond Grid plug-ins</a></strong><br>
closed desktop plug-ins; UI and state-visualization reference<br>
<img src="assets/tags/desktop-ui.svg" height="22" alt="Desktop, mobile, web and embedded UI preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>macOS/Windows, AU/VST3/standalone (varies by product)</code>
</td>
</tr>
</table>


### Modular, spatial audio and panel tooling

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/nun4tak--sp4t-repo.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/nun4tak--sp4t-repo.md">SP4T</a></strong><br>
Ambisonics modules/effects<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>VCV Rack</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/spatial-audio-framework--repo.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/spatial-audio-framework--repo.md">Spatial Audio Framework</a></strong><br>
spatial DSP engine<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>C / desktop/embedded</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/ariasalvatrice--aria-modules.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/ariasalvatrice--aria-modules.md">AriaModules</a></strong><br>
synth/sequencer modules<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>VCV Rack</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/vcvrack--license.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/vcvrack--license.md">VCV Rack</a></strong><br>
modular host/SDK<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>Windows, macOS, Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/vcvrack--component-library.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/vcvrack--component-library.md">VCV Component Library</a></strong><br>
UI assets/components<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>VCV Rack/SVG</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/gabriel-roth--vcv-panel-gen.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/gabriel-roth--vcv-panel-gen.md">vcv-panel-gen</a></strong><br>
panel generator<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>Web/SVG/VCV</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/ratpi--eurorack-panel-designer.md"><img src="assets/previews/network.svg" width="160" alt="Modular, spatial audio and panel tooling preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/ratpi--eurorack-panel-designer.md">Eurorack Panel Designer</a></strong><br>
panel generator<br>
<img src="assets/tags/modular-spatial.svg" height="22" alt="Modular, spatial audio and panel tooling preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>Web/SVG</code>
</td>
</tr>
</table>


### Elektron Digitone II and Digi

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/official-digitone-ii-docs.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/official-digitone-ii-docs.md">Digitone II OS</a></strong><br>
official firmware/OS<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>Digitone II</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/angellinares--dn2-firmware-explore.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/angellinares--dn2-firmware-explore.md">dn2_firmware_explore / dnfw</a></strong><br>
firmware toolchain/patcher<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>Digitone II OS 1.11+</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/angellinares--dn2-firmware-explore-site.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/angellinares--dn2-firmware-explore-site.md">Digitone II Mods browser tools</a></strong><br>
local firmware utilities<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>browser</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/complex-ping--overtone.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/complex-ping--overtone.md">Overtone 1.6</a></strong><br>
custom firmware: synths, effects, sequencing<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>Digitone II OS 1.12</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/complex-ping--overtone-site.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/complex-ping--overtone-site.md">Overtone Builder</a></strong><br>
local firmware builder<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>browser</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/naturarum--dn2-cfw.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/naturarum--dn2-cfw.md">Digiwerk / dn2-cfw</a></strong><br>
custom firmware/DSP patches<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/nzimas--digirust.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/nzimas--digirust.md">digirust</a></strong><br>
firmware research/patcher<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II OS 1.12</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/elekloader--elekloader.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/elekloader--elekloader.md">Elekloader</a></strong><br>
mod loader/device cores<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digi devices, experimental DN2</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/elekloader--digiemu.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/elekloader--digiemu.md">digiemu</a></strong><br>
firmware emulator/headless checker<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>Digitakt/Digitone mk1, Models</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/eleklabs--digikit.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/eleklabs--digikit.md">ElekLabs/digikit</a></strong><br>
stock firmware emulator/UI capture<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II OS 1.12</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/zooloo303--digi-roll.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/zooloo303--digi-roll.md">digi-roll</a></strong><br>
pattern/SysEx research tools<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/xrcstrecords--syxgrid-digitone-ii.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/xrcstrecords--syxgrid-digitone-ii.md">SyxGrid Digitone II</a></strong><br>
project/preset/pattern editor<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Web MIDI / Digitone II</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/christofmuc--knobkraft-orm.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/christofmuc--knobkraft-orm.md">KnobKraft Orm</a></strong><br>
SysEx librarian<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>desktop / MIDI devices</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/prestonjames3--dn2-preset-manager.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/prestonjames3--dn2-preset-manager.md">DN2 Preset Manager</a></strong><br>
preset librarian/editor<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/d-huck--libdigitone.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/d-huck--libdigitone.md">libdigitone</a></strong><br>
SysEx parser/library<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Python / Digitone mk1</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/pencilresearch--midi.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/pencilresearch--midi.md">Pencil Research MIDI map</a></strong><br>
CC/NRPN data/tooling<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II / MIDI</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/armio--dn2-dt2-firmware-research.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/armio--dn2-dt2-firmware-research.md">DN2/DT2 firmware research tools</a></strong><br>
firmware/USB/storage research<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Digitone II, Digitakt II</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/drive--digitone-ii-lxr02-engines.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--digitone-ii-lxr02-engines.md">DN2 LXR-02 Engines v1.0</a></strong><br>
unofficial firmware: four drum machines<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>Digitone II; declared OS 1.10E base</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md"><img src="assets/previews/network.svg" width="160" alt="Elektron Digitone II and Digi preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md">DN2 Song Mode Augmented</a></strong><br>
experimental firmware: Song Mode extensions<br>
<img src="assets/tags/elektron.svg" height="22" alt="Elektron Digitone II and Digi preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>Digitone II; declared OS 1.10E base</code>
</td>
</tr>
</table>


### Roland SP-404MKII

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/official-sp-404mkii-docs.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/official-sp-404mkii-docs.md">SP-404MKII System Program</a></strong><br>
official firmware<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>SP-404MKII</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/klangfeld-labs--doom-os.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/klangfeld-labs--doom-os.md">DOOM OS</a></strong><br>
custom OS: sequencer, instruments, automation<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>SP-404MKII 5.52 base</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/tracelistener--sp-etc.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/tracelistener--sp-etc.md">SP-ETC</a></strong><br>
sound generator, synth kits, MIDI<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>SP-404MKII / DOOM OS</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/danielmcc123--doom-os-midi-conductor.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/danielmcc123--doom-os-midi-conductor.md">MIDI Conductor</a></strong><br>
MIDI sequencer/controller firmware<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>SP-404MKII</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/freakier-firmware--side-piece.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/freakier-firmware--side-piece.md">Side-Piece</a></strong><br>
effects/LFO/Euclidean firmware layer<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>SP-404MKII</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/littletools404--404busdriver.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/littletools404--404busdriver.md">404busdriver</a></strong><br>
FX-bus Web MIDI controller<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>browser / SP-404MKII</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/pauldavisf--sp404-pattern-exporter.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/pauldavisf--sp404-pattern-exporter.md">SP404 Pattern Exporter</a></strong><br>
pattern/stem exporter<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Windows, macOS / USB</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/moahbeatlab--404tui.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/moahbeatlab--404tui.md">404tui</a></strong><br>
project editor, sequencer, sampler tools, replay<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>desktop, browser, R36S / USB</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/sp404community--sp-404mk2-shortcuts.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/sp404community--sp-404mk2-shortcuts.md">SP-404MK2 Shortcuts</a></strong><br>
manual parser/JSON/translation scripts<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Python/Web</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/mudb0y--tallfree.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/mudb0y--tallfree.md">Tallfree</a></strong><br>
screen reader, hooks, engine/QEMU tools<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>SP-404MKII</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/iare-digital--open404.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/iare-digital--open404.md">open404</a></strong><br>
USB protocol, backup and format toolkit<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>desktop / SP-404MKII</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/nickpetty--dm-404.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/nickpetty--dm-404.md">dm-404</a></strong><br>
firmware emulator and VST3 link<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>QEMU, desktop, DAW</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/irpina--sampson-sample-manager.md"><img src="assets/previews/device.svg" width="160" alt="Roland SP-404MKII preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/irpina--sampson-sample-manager.md">Sampson Sample Manager</a></strong><br>
sample manager/converter<br>
<img src="assets/tags/roland.svg" height="22" alt="Roland SP-404MKII preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>desktop / SP-404MKII, MPC</code>
</td>
</tr>
</table>


### Akai MPC

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/official-mpc-one-g2-docs.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/official-mpc-one-g2-docs.md">MPC OS</a></strong><br>
official OS/firmware<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>MPC One G2 and MPC standalone</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/inmusic-software--mpc-plugin-builder-sdk.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/inmusic-software--mpc-plugin-builder-sdk.md">MPC Plugin Builder SDK</a></strong><br>
instrument/effect SDK, host simulator and agent skills<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>MPC OS, ARM, desktop host</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/keremimo--melodee-sample.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/keremimo--melodee-sample.md">Melodee</a></strong><br>
groovebox, sampler, synth/plug-in host and sequencer<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>MPC Sample 1.3.0.12</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/snarebes--sampqol-os.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/snarebes--sampqol-os.md">SampQOL OS</a></strong><br>
SD-card OS/QOL mod, sampler/sequencer/mixer<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>MPC Sample 1.3.0.12</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/ioma8--mpc-minimod.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/ioma8--mpc-minimod.md">MiniMod</a></strong><br>
Rust mod, DSP/sample utility and converter/research<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>MPC Sample</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md">Rhythmer OS</a></strong><br>
groovebox, synth/sampler engines, generative sequencing<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>MPC Sample</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/fannon--mpc-one-g2-qfg-bitwig-controller.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/fannon--mpc-one-g2-qfg-bitwig-controller.md">MPC One G2 Bitwig controller</a></strong><br>
DAW controller script<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Bitwig / JavaScript / MPC One G2</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/thekikgen--mpc-livexplore.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/thekikgen--mpc-livexplore.md">MPC-LiveXplore</a></strong><br>
firmware/Linux exploration utilities<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>MPC Live/X/Force/One</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/thekikgen--mpclivexplore-libs.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/thekikgen--mpclivexplore-libs.md">MPCLiveXplore-libs</a></strong><br>
MIDI/ALSA/LD_PRELOAD research tools<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>MPC standalone Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/liotier--akaimpc.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/liotier--akaimpc.md">AkaiMPC</a></strong><br>
progression/project parser/generator<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>MPC family / Python</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/kurtjcu--mpc-project-file-definitions.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/kurtjcu--mpc-project-file-definitions.md">MPC project definitions</a></strong><br>
XPJ format definitions/analysis<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>MPC OS 3.7+</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/p3r7--mpc-tools.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/p3r7--mpc-tools.md">mpc-tools</a></strong><br>
CLI and Kaitai format tools<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>MPC2000XL formats</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/akai/akai-preservation-society--open-akai-research.md"><img src="assets/previews/device.svg" width="160" alt="Akai MPC preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/akai-preservation-society--open-akai-research.md">open-akai-research</a></strong><br>
ROM/storage/format research tools<br>
<img src="assets/tags/akai.svg" height="22" alt="Akai MPC preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>vintage MPC/S-series</code>
</td>
</tr>
</table>


### Handheld Linux, Android and appliance OS

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/android--audio-input.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/android--audio-input.md">Android audio stack</a></strong><br>
OS/audio input API<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>Android handhelds</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/arkos--repo.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/arkos--repo.md">ArkOS</a></strong><br>
handheld Linux OS<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>Anbernic/RK handhelds</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/darkos--build-rg353v.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/darkos--build-rg353v.md">dArkOS</a></strong><br>
handheld Linux OS/build<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>RG353V</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/rocknix--rg353.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/rocknix--rg353.md">ROCKNIX</a></strong><br>
mainline-oriented handheld OS<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>RG353 family</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/knulli--supported-devices.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/knulli--supported-devices.md">KNULLI</a></strong><br>
handheld Linux OS<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>TrimUI/Anbernic and others</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/nextui--issue-891-midi-as-dac.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/nextui--issue-891-midi-as-dac.md">NextUI</a></strong><br>
handheld OS/runtime<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>TrimUI devices</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/minui-zero--audio-latency.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/minui-zero--audio-latency.md">MinUI-Zero</a></strong><br>
handheld OS/runtime<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>constrained handhelds</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/spruceos--issue-1616-audio-noise.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/spruceos--issue-1616-audio-noise.md">spruceOS</a></strong><br>
handheld OS/runtime<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>TrimUI Brick Pro</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/tortos--installer.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/tortos--installer.md">TortOS / Installer</a></strong><br>
Buildroot OS and installer<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>TrimUI Brick</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/reddit--turborelic-yocto.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--turborelic-yocto.md">TurboRelic / Yocto</a></strong><br>
custom Linux distribution<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>RG353V</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/nerves--rg40xxv.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/nerves--rg40xxv.md">Nerves image</a></strong><br>
appliance Linux/BEAM runtime<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>RG40XX V</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/handkit--repo.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/handkit--repo.md">Handkit</a></strong><br>
SDK/toolchain/packaging<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>Brick Pro/NextUI, ARM64</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/brickworld--github.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/brickworld--github.md">BrickWorld suite</a></strong><br>
BrickSampler, BrickLooper, BrickTape, BrickFX, BrickAmbientFX<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>TrimUI Brick / KNULLI</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/grainbrick--2.0-release.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/grainbrick--2.0-release.md">GrainBrick 2.0</a></strong><br>
granular sampler/synth/groovebox<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>TrimUI Brick, RG40XXV / KNULLI</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/choochootracker--manual.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/choochootracker--manual.md">ChooChooTracker</a></strong><br>
tracker/sampler/recorder<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>handheld Linux / SDL</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/echofield--readme.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/echofield--readme.md">ECHOFIELD</a></strong><br>
granular sampler/effect<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>R36S / SDL2/ALSA</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/trackwerk--readme.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trackwerk--readme.md">TrackWerk</a></strong><br>
multitrack workstation<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>KNULLI/Android targets</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/pocket-synth--readme.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/pocket-synth--readme.md">Pocket Synth</a></strong><br>
synthesizer<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>R36S / SDL2</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/euclidtrack--repo.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/euclidtrack--repo.md">EUCLIDTRACK</a></strong><br>
synth/sequencer/groovebox<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>TrimUI Brick Pro</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/polybrik--repo.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/polybrik--repo.md">PolyBrik</a></strong><br>
tracker/synth/sample workstation<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>Brick Pro / NextUI</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/m8tape--repo.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/m8tape--repo.md">M8Tape</a></strong><br>
multichannel recorder<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>handheld Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/reddit--ozma-groovebox.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--ozma-groovebox.md">OZMA</a></strong><br>
pocket groovebox/sequencer<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>TrimUI Brick</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/reddit--retrohub-brick.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--retrohub-brick.md">RetroHub</a></strong><br>
launcher/toolbox<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>TrimUI Brick</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/reddit--truepod-brick-pro-usb-dac.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--truepod-brick-pro-usb-dac.md">TruePOD</a></strong><br>
music player / USB DAC utility<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>TrimUI Brick Pro</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/trimui--resources.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trimui--resources.md">TrimUI Brick Resources / brickio</a></strong><br>
device integration/scripts<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>TrimUI Brick</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/trimui-fixes--usb-dac.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trimui-fixes--usb-dac.md">trimui-fixes</a></strong><br>
USB audio routing scripts<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-d.svg" height="22" alt="Reuse D"><br>
<code>TrimUI Brick</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/devices/roland/moahbeatlab--404tui.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/moahbeatlab--404tui.md">404tui / sp404h</a></strong><br>
SP-404 editor/sequencer frontend<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>R36S / ArkOS</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/r36s--arch-r.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--arch-r.md">Arch R</a></strong><br>
OS and build tooling<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-c.svg" height="22" alt="Reuse C"><br>
<code>R36S / Arch Linux ARM</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/r36s--arkos4clone.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--arkos4clone.md">ArkOS4Clone</a></strong><br>
DTB and porting tools<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>R36S clones / Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/r36s--darkosre.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--darkosre.md">dArkOSRE-R36</a></strong><br>
firmware and revision matrix<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>R36S and clones</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md">PocketSynth (Harmonic Systems)</a></strong><br>
sample synthesizer and USB-MIDI bridge<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>R36S / ArkOS / Godot 3.5</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/r36s--programming.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--programming.md">Programming the R36S</a></strong><br>
SDL2/ALSA tutorial and examples<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-a.svg" height="22" alt="Reuse A"><br>
<code>R36S / ArkOS-like Linux</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/platforms/handheld-linux/r36s--rhythm.md"><img src="assets/previews/handheld.svg" width="160" alt="Handheld Linux, Android and appliance OS preview"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--rhythm.md">RHYTHM</a></strong><br>
drum machine and sampler<br>
<img src="assets/tags/handheld.svg" height="22" alt="Handheld Linux, Android and appliance OS preview"> <img src="assets/tags/reuse-b.svg" height="22" alt="Reuse B"><br>
<code>R36S / ArkOS / Linux</code>
</td>
</tr>
</table>


### monome norns

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/monome--norns-studies.md"><img src="assets/previews/device.svg" width="160" alt="monome norns preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/monome--norns-studies.md">norns studies</a></strong><br>
Lua application examples<br>
<img src="assets/tags/norns.svg" height="22" alt="monome norns preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>norns</code>
</td>
</tr>
</table>

<table>
<tr>
<td width="176" valign="top"><a href="sources/ui/monome--norns-ui.md"><img src="assets/previews/device.svg" width="160" alt="monome norns preview"></a></td>
<td valign="top">
<strong><a href="sources/ui/monome--norns-ui.md">norns UI library</a></strong><br>
device-native UI toolkit<br>
<img src="assets/tags/norns.svg" height="22" alt="monome norns preview"> <img src="assets/tags/reuse-unknown.svg" height="22" alt="Reuse ?"><br>
<code>norns / Lua</code>
</td>
</tr>
</table>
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

