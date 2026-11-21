# music-dev-base

[Русский](README.md) · [English](README.en.md)  
**Владелец и maintainer:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

Техническая база по DSP, MIDI, плагинам, интерфейсам и программируемым музыкальным устройствам.

[Знания](#карта-знаний) · [Устройства](#устройства-и-среды) · [ПО](#каталог-по) · [Доноры](#открытые-компоненты-и-доноры) · [Исследования](#очередь-исследований) · [Источники](sources/README.md) · [Мониторинг](maintenance/README.md)

> [!NOTE]
<!-- BEGIN GENERATED STATUS -->
> **Обновлено 21 ноября 2026.** Добавлены паттерны интерфейсов Frond Grid: graph, curve, map, event и diagnostic representations с агентским контрактом для desktop, mobile и firmware; Drive-исследования DN2 сохранены без бинарников. Квартально отслеживаются **161 внешних источников**.
<!-- END GENERATED STATUS -->

## Карта знаний

| Раздел | Перейти | Содержание |
| --- | --- | --- |
| Research | [карта](docs/research/README.md) | тембр, восприятие, язык, аудиомодели и датасеты |
| Audio & DSP | [источники](sources/dsp/README.md) | synthesis, sampling, effects, audio I/O |
| MIDI / SysEx | [источники](sources/midi-sysex/README.md) | protocols, messages, parameter exchange |
| Frameworks | [каталог](sources/audio-frameworks/README.md) | plug-in APIs, app frameworks, audio backends |
| Hardware | [устройства](docs/devices/README.md) | firmware, specifications, protocols |
| Platforms | [handheld Linux](docs/platforms/handheld-linux/README.md) | OS, runtime, ARM64, ALSA/SDL |
| Interfaces | [UI research](docs/ui/README.md) | desktop, touch, web, firmware и modular UI |
| Agent skills | [каталог](docs/agent-skills/README.md) | навыки разработки ПО, Web Audio и интерфейсов |
| Software | [матрица](docs/software-examples/README.md) | applications, examples, licensing |

## Устройства и среды

| Профиль | Что находится внутри |
| --- | --- |
| [Elektron Digitone II](docs/devices/digitone-ii/README.md) | manuals, MIDI/SysEx, tools, firmware research |
| [Akai MPC Sample](docs/devices/mpc-sample/README.md) | Rhythmer OS, Melodee, SampQOL OS, MiniMod, plug-in hosting и исследования workflow/форматов |
| [Akai MPC One G2](docs/devices/mpc-one-g2/README.md) | MPC OS, MIDI, projects, external VST2 SDK |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.md) | MIDI, projects, DOOM OS, SP-ETC, 404tui и performance replay |
| [Anbernic RG353V](docs/platforms/handheld-linux/rg353v.md) | Linux/Android, ALSA, microphone path |
| [TrimUI Brick / Brick Pro](docs/platforms/handheld-linux/trimui-brick-development.md) | SDK, audio/MIDI architecture, apps, известные отказы и test plan |
| [MOTU M2](docs/devices/motu-m2/README.md) | USB audio и measurement layer |
| [monome norns](docs/ui/norns-patterns.md) | Lua, scripts, UI patterns |


## Каталог ПО

<!-- BEGIN GENERATED SOFTWARE CATALOG -->
Полный индекс программных проектов, ОС, прошивок, плагинных технологий, движков и скриптов формируется из метаданных карточек.

**Типы применения:** OS/firmware · sampler · synth · sequencer/groovebox · effect/DSP · engine/framework/API · editor/librarian · utility/script · emulator/research · UI toolkit · driver/audio I/O.

**Reuse:** A permissive · B copyleft · C mixed/conditional · D reference only · ? не классифицировано.

### Desktop, mobile, web и embedded UI

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [MOTU M-Series software](sources/devices/motu-m2/official-software.md) | driver, firmware, audio I/O | Windows, macOS, USB Audio | ? |
| [CLAP](sources/audio-frameworks/clap.md) | plug-in API | Windows, macOS, Linux | A |
| [JUCE](sources/ui/juce-framework--juce.md) | app/plug-in framework | desktop, mobile, plug-in hosts | C |
| [iPlug2](sources/ui/iplug2--iplug2.md) | app/plug-in framework | desktop, mobile, web | A |
| [RtAudio](sources/audio-frameworks/rtaudio.md) | audio I/O API | Windows, macOS, Linux | ? |
| [VSTGUI](sources/ui/steinbergmedia--vstgui.md) | plug-in UI toolkit | VST/AU/AAX hosts | A |
| [AudioKitUI](sources/ui/audiokit--audiokit-ui.md) | audio UI/visualization | iOS, macOS | A |
| [AudioKit Controls](sources/ui/audiokit--controls.md) | knobs, sliders, pads | SwiftUI / Apple | A |
| [audio/ui](sources/ui/cutoff--audio-ui.md) | accessible audio controls | React, Vue, Svelte, Web | A |
| [webaudio-controls](sources/ui/g200kg--webaudio-controls.md) | audio Web Components | browser | ? |
| [Web Audio Modules API](sources/ui/webaudiomodules--api.md) | browser plug-in API | Web Audio | ? |
| [Dear ImGui](sources/ui/ocornut--imgui.md) | immediate-mode engineering UI | C++ desktop/tools | A |
| [Nuklear](sources/ui/immediate-mode-ui--nuklear.md) | constrained immediate UI | C / embedded/desktop | A |
| [LVGL](sources/ui/lvgl--lvgl.md) | firmware UI toolkit | MCU / embedded display | A |
| [Qt for MCUs](sources/ui/qt--qt-for-mcus.md) | firmware UI framework | MCU / embedded display | C |
| [Faceplate](sources/ui/faceplate--github-unavailable.md) | visual audio-plugin UI designer | JUCE WebView / desktop | D |
| [Tracker 16 beta](sources/devices/elektron/drive--tracker-16-beta.md) | Note Grid tracker/sequencer (справочный закрытый beta-проект) | macOS Apple Silicon / Bitwig Studio 6.1–6.1.5 | D |
| [Frond Grid plug-ins](sources/ui/frond-grid.md) | закрытые desktop plug-ins; reference для UI и визуализации состояния | macOS/Windows, AU/VST3/standalone (зависит от продукта) | D |

### Modular, spatial audio и panel tooling

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [SP4T](sources/ui/nun4tak--sp4t-repo.md) | Ambisonics modules/effects | VCV Rack | B |
| [Spatial Audio Framework](sources/ui/spatial-audio-framework--repo.md) | spatial DSP engine | C / desktop/embedded | C |
| [AriaModules](sources/ui/ariasalvatrice--aria-modules.md) | synth/sequencer modules | VCV Rack | C |
| [VCV Rack](sources/ui/vcvrack--license.md) | modular host/SDK | Windows, macOS, Linux | C |
| [VCV Component Library](sources/ui/vcvrack--component-library.md) | UI assets/components | VCV Rack/SVG | D |
| [vcv-panel-gen](sources/ui/gabriel-roth--vcv-panel-gen.md) | panel generator | Web/SVG/VCV | A |
| [Eurorack Panel Designer](sources/ui/ratpi--eurorack-panel-designer.md) | panel generator | Web/SVG | A |

### Elektron Digitone II и Digi

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [Digitone II OS](sources/devices/elektron/official-digitone-ii-docs.md) | official firmware/OS | Digitone II | D |
| [dn2_firmware_explore / dnfw](sources/devices/elektron/angellinares--dn2-firmware-explore.md) | firmware toolchain/patcher | Digitone II OS 1.11+ | B |
| [Digitone II Mods browser tools](sources/devices/elektron/angellinares--dn2-firmware-explore-site.md) | local firmware utilities | browser | B |
| [Overtone 1.6](sources/devices/elektron/complex-ping--overtone.md) | custom firmware: synths, effects, sequencing | Digitone II OS 1.12 | B |
| [Overtone Builder](sources/devices/elektron/complex-ping--overtone-site.md) | local firmware builder | browser | B |
| [Digiwerk / dn2-cfw](sources/devices/elektron/naturarum--dn2-cfw.md) | custom firmware/DSP patches | Digitone II | ? |
| [digirust](sources/devices/elektron/nzimas--digirust.md) | firmware research/patcher | Digitone II OS 1.12 | ? |
| [Elekloader](sources/devices/elektron/elekloader--elekloader.md) | mod loader/device cores | Digi devices, experimental DN2 | ? |
| [digiemu](sources/devices/elektron/elekloader--digiemu.md) | firmware emulator/headless checker | Digitakt/Digitone mk1, Models | B |
| [ElekLabs/digikit](sources/devices/elektron/eleklabs--digikit.md) | stock firmware emulator/UI capture | Digitone II OS 1.12 | ? |
| [digi-roll](sources/devices/elektron/zooloo303--digi-roll.md) | pattern/SysEx research tools | Digitone II | ? |
| [SyxGrid Digitone II](sources/devices/elektron/xrcstrecords--syxgrid-digitone-ii.md) | project/preset/pattern editor | Web MIDI / Digitone II | ? |
| [KnobKraft Orm](sources/devices/elektron/christofmuc--knobkraft-orm.md) | SysEx librarian | desktop / MIDI devices | B |
| [DN2 Preset Manager](sources/devices/elektron/prestonjames3--dn2-preset-manager.md) | preset librarian/editor | Digitone II | ? |
| [libdigitone](sources/devices/elektron/d-huck--libdigitone.md) | SysEx parser/library | Python / Digitone mk1 | ? |
| [Pencil Research MIDI map](sources/devices/elektron/pencilresearch--midi.md) | CC/NRPN data/tooling | Digitone II / MIDI | ? |
| [DN2/DT2 firmware research tools](sources/devices/elektron/armio--dn2-dt2-firmware-research.md) | firmware/USB/storage research | Digitone II, Digitakt II | ? |
| [DN2 LXR-02 Engines v1.0](sources/devices/elektron/drive--digitone-ii-lxr02-engines.md) | неофициальная firmware: четыре drum machines | Digitone II; заявленная база OS 1.10E | D |
| [DN2 Song Mode Augmented](sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md) | экспериментальная firmware: расширения Song Mode | Digitone II; заявленная база OS 1.10E | D |

### Roland SP-404MKII

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [SP-404MKII System Program](sources/devices/roland/official-sp-404mkii-docs.md) | official firmware | SP-404MKII | D |
| [DOOM OS](sources/devices/roland/klangfeld-labs--doom-os.md) | custom OS: sequencer, instruments, automation | SP-404MKII 5.52 base | ? |
| [SP-ETC](sources/devices/roland/tracelistener--sp-etc.md) | sound generator, synth kits, MIDI | SP-404MKII / DOOM OS | ? |
| [MIDI Conductor](sources/devices/roland/danielmcc123--doom-os-midi-conductor.md) | MIDI sequencer/controller firmware | SP-404MKII | ? |
| [Side-Piece](sources/devices/roland/freakier-firmware--side-piece.md) | effects/LFO/Euclidean firmware layer | SP-404MKII | D |
| [404busdriver](sources/devices/roland/littletools404--404busdriver.md) | FX-bus Web MIDI controller | browser / SP-404MKII | ? |
| [SP404 Pattern Exporter](sources/devices/roland/pauldavisf--sp404-pattern-exporter.md) | pattern/stem exporter | Windows, macOS / USB | ? |
| [404tui](sources/devices/roland/moahbeatlab--404tui.md) | project editor, sequencer, sampler tools, replay | desktop, browser, R36S / USB | B |
| [SP-404MK2 Shortcuts](sources/devices/roland/sp404community--sp-404mk2-shortcuts.md) | manual parser/JSON/translation scripts | Python/Web | ? |
| [Tallfree](sources/devices/roland/mudb0y--tallfree.md) | screen reader, hooks, engine/QEMU tools | SP-404MKII | ? |
| [open404](sources/devices/roland/iare-digital--open404.md) | USB protocol, backup and format toolkit | desktop / SP-404MKII | ? |
| [dm-404](sources/devices/roland/nickpetty--dm-404.md) | firmware emulator and VST3 link | QEMU, desktop, DAW | ? |
| [Sampson Sample Manager](sources/devices/roland/irpina--sampson-sample-manager.md) | sample manager/converter | desktop / SP-404MKII, MPC | ? |

### Akai MPC

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [MPC OS](sources/devices/akai/official-mpc-one-g2-docs.md) | official OS/firmware | MPC One G2 и MPC standalone | D |
| [MPC Plugin Builder SDK](sources/devices/akai/inmusic-software--mpc-plugin-builder-sdk.md) | instrument/effect SDK, host simulator и agent skills | MPC OS, ARM, desktop host | A |
| [Melodee](sources/devices/akai/keremimo--melodee-sample.md) | groovebox, sampler, synth/plug-in host, sequencer | MPC Sample 1.3.0.12 | B |
| [SampQOL OS](sources/devices/akai/snarebes--sampqol-os.md) | SD-card OS/QOL mod, sampler/sequencer/mixer | MPC Sample 1.3.0.12 | D |
| [MiniMod](sources/devices/akai/ioma8--mpc-minimod.md) | Rust mod, DSP/sample utility, converter/research | MPC Sample | A |
| [Rhythmer OS](sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md) | groovebox, synth/sampler engines, generative sequencing | MPC Sample | C |
| [MPC One G2 Bitwig controller](sources/devices/akai/fannon--mpc-one-g2-qfg-bitwig-controller.md) | DAW controller script | Bitwig / JavaScript / MPC One G2 | ? |
| [MPC-LiveXplore](sources/devices/akai/thekikgen--mpc-livexplore.md) | firmware/Linux exploration utilities | MPC Live/X/Force/One | ? |
| [MPCLiveXplore-libs](sources/devices/akai/thekikgen--mpclivexplore-libs.md) | MIDI/ALSA/LD_PRELOAD research tools | MPC standalone Linux | ? |
| [AkaiMPC](sources/devices/akai/liotier--akaimpc.md) | progression/project parser/generator | MPC family / Python | ? |
| [MPC project definitions](sources/devices/akai/kurtjcu--mpc-project-file-definitions.md) | XPJ format definitions/analysis | MPC OS 3.7+ | ? |
| [mpc-tools](sources/devices/akai/p3r7--mpc-tools.md) | CLI and Kaitai format tools | MPC2000XL formats | ? |
| [open-akai-research](sources/devices/akai/akai-preservation-society--open-akai-research.md) | ROM/storage/format research tools | vintage MPC/S-series | ? |

### Handheld Linux, Android и appliance OS

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [Android audio stack](sources/platforms/handheld-linux/android--audio-input.md) | OS/audio input API | Android handhelds | C |
| [ArkOS](sources/platforms/handheld-linux/arkos--repo.md) | handheld Linux OS | Anbernic/RK handhelds | ? |
| [dArkOS](sources/platforms/handheld-linux/darkos--build-rg353v.md) | handheld Linux OS/build | RG353V | ? |
| [ROCKNIX](sources/platforms/handheld-linux/rocknix--rg353.md) | mainline-oriented handheld OS | RG353 family | ? |
| [KNULLI](sources/platforms/handheld-linux/knulli--supported-devices.md) | handheld Linux OS | TrimUI/Anbernic и другие | ? |
| [NextUI](sources/platforms/handheld-linux/nextui--issue-891-midi-as-dac.md) | handheld OS/runtime | TrimUI devices | ? |
| [MinUI-Zero](sources/platforms/handheld-linux/minui-zero--audio-latency.md) | handheld OS/runtime | constrained handhelds | B |
| [spruceOS](sources/platforms/handheld-linux/spruceos--issue-1616-audio-noise.md) | handheld OS/runtime | TrimUI Brick Pro | ? |
| [TortOS / Installer](sources/platforms/handheld-linux/tortos--installer.md) | Buildroot OS and installer | TrimUI Brick | B |
| [TurboRelic / Yocto](sources/platforms/handheld-linux/reddit--turborelic-yocto.md) | custom Linux distribution | RG353V | ? |
| [Nerves image](sources/platforms/handheld-linux/nerves--rg40xxv.md) | appliance Linux/BEAM runtime | RG40XX V | ? |
| [Handkit](sources/platforms/handheld-linux/handkit--repo.md) | SDK/toolchain/packaging | Brick Pro/NextUI, ARM64 | A |
| [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md) | BrickSampler, BrickLooper, BrickTape, BrickFX, BrickAmbientFX | TrimUI Brick / KNULLI | B |
| [GrainBrick 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md) | granular sampler/synth/groovebox | TrimUI Brick, RG40XXV / KNULLI | D |
| [ChooChooTracker](sources/platforms/handheld-linux/choochootracker--manual.md) | tracker/sampler/recorder | handheld Linux / SDL | ? |
| [ECHOFIELD](sources/platforms/handheld-linux/echofield--readme.md) | granular sampler/effect | R36S / SDL2/ALSA | A |
| [TrackWerk](sources/platforms/handheld-linux/trackwerk--readme.md) | multitrack workstation | KNULLI/Android targets | B |
| [Pocket Synth](sources/platforms/handheld-linux/pocket-synth--readme.md) | synthesizer | R36S / SDL2 | A |
| [EUCLIDTRACK](sources/platforms/handheld-linux/euclidtrack--repo.md) | synth/sequencer/groovebox | TrimUI Brick Pro | D |
| [PolyBrik](sources/platforms/handheld-linux/polybrik--repo.md) | tracker/synth/sample workstation | Brick Pro / NextUI | C |
| [M8Tape](sources/platforms/handheld-linux/m8tape--repo.md) | multichannel recorder | handheld Linux | D |
| [OZMA](sources/platforms/handheld-linux/reddit--ozma-groovebox.md) | pocket groovebox/sequencer | TrimUI Brick | ? |
| [RetroHub](sources/platforms/handheld-linux/reddit--retrohub-brick.md) | launcher/toolbox | TrimUI Brick | ? |
| [TruePOD](sources/platforms/handheld-linux/reddit--truepod-brick-pro-usb-dac.md) | music player / USB DAC utility | TrimUI Brick Pro | ? |
| [TrimUI Brick Resources / brickio](sources/platforms/handheld-linux/trimui--resources.md) | device integration/scripts | TrimUI Brick | D |
| [trimui-fixes](sources/platforms/handheld-linux/trimui-fixes--usb-dac.md) | USB audio routing scripts | TrimUI Brick | D |
| [404tui / sp404h](sources/devices/roland/moahbeatlab--404tui.md) | SP-404 editor/sequencer frontend | R36S / ArkOS | B |
| [Arch R](sources/platforms/handheld-linux/r36s--arch-r.md) | ОС и build tooling | R36S / Arch Linux ARM | C |
| [ArkOS4Clone](sources/platforms/handheld-linux/r36s--arkos4clone.md) | инструменты DTB и портирования | клоны R36S / Linux | A |
| [dArkOSRE-R36](sources/platforms/handheld-linux/r36s--darkosre.md) | прошивка и матрица ревизий | R36S и клоны | ? |
| [PocketSynth (Harmonic Systems)](sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md) | сэмплерный синтезатор и USB-MIDI мост | R36S / ArkOS / Godot 3.5 | A |
| [Programming the R36S](sources/platforms/handheld-linux/r36s--programming.md) | руководство и примеры SDL2/ALSA | R36S / ArkOS-подобный Linux | A |
| [RHYTHM](sources/platforms/handheld-linux/r36s--rhythm.md) | драм-машина и сэмплер | R36S / ArkOS / Linux | B |

### monome norns

| ПО | Применение | Платформа | Reuse |
| --- | --- | --- | --- |
| [norns studies](sources/ui/monome--norns-studies.md) | Lua application examples | norns | ? |
| [norns UI library](sources/ui/monome--norns-ui.md) | device-native UI toolkit | norns / Lua | ? |
<!-- END GENERATED SOFTWARE CATALOG -->

## Открытые компоненты и доноры

[Полная лицензионная карта](docs/software-examples/licensing-and-donors.md)

| Reuse | Проекты | Условия |
| --- | --- | --- |
| **Permissive** | MPC Plugin Builder SDK, MiniMod, Handkit, ECHOFIELD, Pocket Synth, iPlug2, VSTGUI, LVGL, Dear ImGui, Nuklear, audio/ui, SAF core, vcv-panel-gen | основной пул доноров; сохранить notices и проверить dependencies |
| **Copyleft** | Melodee, BrickWorld, TrackWerk, SP4T, dn2_firmware_explore, digiemu, Rhythmer OS, 404tui | только GPL-compatible продукты |
| **Conditional** | PolyBrik, JUCE modules, VCV Rack code, AriaModules | mixed/component-specific terms; сверить лицензионную карту |
| **Reference only** | SampQOL OS, GrainBrick, EUCLIDTRACK, M8Tape, brickio/TrimUI Resources, VCV graphics, Faceplate | закрытый код или неподтверждённая лицензия; реализацию не копировать |

> [!IMPORTANT]
> Наличие исходников не означает разрешение на перенос. Проверяются LICENSE на pinned commit, file headers, dependencies, fonts, samples и assets.

## Очередь исследований

| ID | Evidence | Progress | Следующее действие |
| --- | --- | --- | --- |
| `MIC-RG353V-001` | source-backed path + external report | Needs validation | [WAV/quality и reboot test](docs/platforms/handheld-linux/mic-validation.md) |
| `MPC-G2-VST` | documented SDK; G2 result отсутствует | Open | [build, scan и load test](docs/devices/mpc-one-g2/plugin-development.md) |
| `SOURCE-LICENSES` | per-source review | Ongoing | сверять LICENSE/NOTICE до импорта |
| `TRIMUI-AUDIO-001` | docs + issues; local device result отсутствует | Needs validation | [USB/MIDI/latency/stability matrix](docs/platforms/handheld-linux/trimui-brick-development.md) |

Evidence: **Documented · External report · Locally verified · Device verified · Hypothesis**  
Progress: **Open · Needs validation · Confirmed · Rejected · Closed · Ongoing**

<details>
<summary><strong>Работа с базой</strong></summary>

- Начните с [карты знаний](#карта-знаний), затем откройте профиль устройства или платформы.
- Сверьте Evidence, firmware/OS и карточки первоисточников.
- Не переносите результат на соседнюю модель без отдельного теста.

[Правила для агентов](AGENTS.md)

</details>

<details>
<summary><strong>Добавление материалов</strong></summary>

Один URL — одна карточка. Фиксируются дата, метод проверки, версия и лицензия. Новая карточка добавляется в индекс раздела и мониторинг.

[Инструкция](CONTRIBUTING.md) · [Шаблон](templates/source.md)

</details>

<details>
<summary><strong>Квартальный мониторинг</strong></summary>

Софт и документация проверяются 17 февраля, мая, августа и ноября: repositories, releases/tags, LICENSE, README, CHANGELOG, manuals, firmware/download pages и сайты проектов.

Мониторинг сообщает об изменениях, но не устанавливает софт и не обновляет знания автоматически.

[Описание мониторинга](maintenance/README.md)

</details>

