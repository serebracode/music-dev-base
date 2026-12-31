# music-dev-base

[Русский](README.md) · [English](README.en.md)  
**Куратор:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

Техническая база по DSP, MIDI, плагинам, интерфейсам и программируемым музыкальным устройствам.

[Знания](#карта-знаний) · [Устройства](#устройства-и-среды) · [ПО](#каталог-по) · [Доноры](#открытые-компоненты-и-доноры) · [Исследования](#очередь-исследований) · [Источники](sources/README.md) · [Мониторинг](maintenance/README.md)

<!-- BEGIN GENERATED STATUS -->
> **Обновлено 31 декабря 2026.** Добавлены UI-референсы MPC: Skin Studio, экранная графика и Q-Links. Квартально отслеживаются **198 внешних источников**.
<!-- END GENERATED STATUS -->

## Карта знаний

<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Spectrogram_of_close_front_unrounded_vowel_(IPA_i).png"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Spectrogram_of_close_front_unrounded_vowel_%28IPA_i%29.png/960px-Spectrogram_of_close_front_unrounded_vowel_%28IPA_i%29.png" width="160" height="91" alt="Спектрограмма гласного [i]"></a></td><td valign="top"><strong><a href="docs/research/README.md">Research</a></strong><br>Тембр, восприятие, язык, аудиомодели и датасеты.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Waveforms.png"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Waveforms.png/960px-Waveforms.png" width="160" height="119" alt="Осциллограммы: синусоида, прямоугольник, треугольник, пила"></a></td><td valign="top"><strong><a href="sources/dsp/README.md">Audio &amp; DSP</a></strong><br>Synthesis, sampling, effects и audio I/O.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Midi_ports_and_cable.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/0/02/Midi_ports_and_cable.jpg" width="160" height="110" alt="MIDI-порты и кабель DIN"></a></td><td valign="top"><strong><a href="sources/midi-sysex/README.md">MIDI / SysEx</a></strong><br>Protocols, messages и parameter exchange.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://github.com/juce-framework/JUCE#readme"><img src="https://assets.juce.com/juce/JUCE_banner_github.png" width="160" height="62" alt="Логотип JUCE: цветное колесо и надпись"></a></td><td valign="top"><strong><a href="sources/audio-frameworks/README.md">Frameworks</a></strong><br>Plug-in APIs, app frameworks и audio backends.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td><td valign="top"><strong><a href="docs/devices/README.md">Hardware</a></strong><br>Firmware, specifications и protocols.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://rocknix.org/devices/anbernic/rg353pmvvs/"><img src="https://rocknix.org/_inc/images/devices/anbernic-rg353.png" width="160" height="81" alt="Anbernic RG353V в центре, RG353PS и RG353M по бокам"></a></td><td valign="top"><strong><a href="docs/platforms/handheld-linux/README.md">Platforms</a></strong><br>OS, runtime, ARM64 и ALSA/SDL.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://github.com/ocornut/imgui#readme"><img src="https://user-images.githubusercontent.com/8225057/190203358-6988b846-0686-480e-8663-1311fbd18abd.jpg" width="160" height="91" alt="Демо-окно Dear ImGui поверх игровой сцены"></a></td><td valign="top"><strong><a href="docs/ui/README.md">Interfaces</a></strong><br>Desktop, touch, web, firmware и modular UI.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://agentskills.io/"><img src="https://agentskills.io/mintlify-assets/_mintlify/favicons/agent-skills/YI_e806pMNwgtBx4/_generated/favicon/android-chrome-192x192.png" width="120" height="120" alt="Значок стандарта Agent Skills"></a></td><td valign="top"><strong><a href="docs/agent-skills/README.md">Agent skills</a></strong><br>Навыки разработки ПО, Web Audio и интерфейсов.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://github.com/moahbeatlab/404tui#readme"><img src="https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/pc-pads.png" width="160" height="91" alt="Интерфейс 404tui с пэдами"></a></td><td valign="top"><strong><a href="docs/software-examples/README.md">Software</a></strong><br>Applications, examples и licensing.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>

## Устройства и среды

<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-hero-600x337.avif" width="160" height="91" alt="Elektron Digitone II"></a></td><td valign="top"><strong><a href="docs/devices/digitone-ii/README.md">Elektron Digitone II</a></strong><br>Manuals, MIDI/SysEx, tools и firmware research.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-sample/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F86d60514dd804e7f85c5c03a7c03aed1?format=webp" width="160" height="91" alt="Akai MPC Sample сверху"></a></td><td valign="top"><strong><a href="docs/devices/mpc-sample/README.md">Akai MPC Sample</a></strong><br>Rhythmer OS, Melodee, SampQOL OS, MiniMod, plug-in hosting и исследования workflow/форматов.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-one-g2/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F208c8c6116d14dee82ae199622f88981?format=webp&width=2000" width="160" height="91" alt="Akai MPC One G2"></a></td><td valign="top"><strong><a href="docs/devices/mpc-one-g2/README.md">Akai MPC One G2</a></strong><br>MPC OS, MIDI, projects и external VST2 SDK.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td><td valign="top"><strong><a href="docs/devices/sp-404mkii/README.md">Roland SP-404MKII</a></strong><br>MIDI, projects, DOOM OS, SP-ETC, 404tui и performance replay.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://rocknix.org/devices/anbernic/rg353pmvvs/"><img src="https://rocknix.org/_inc/images/devices/anbernic-rg353.png" width="160" height="81" alt="Anbernic RG353V в центре, RG353PS и RG353M по бокам"></a></td><td valign="top"><strong><a href="docs/platforms/handheld-linux/rg353v.md">Anbernic RG353V</a></strong><br>Linux/Android, ALSA и microphone path.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&width=800" width="120" height="120" alt="TrimUI Brick"></a></td><td valign="top"><strong><a href="docs/platforms/handheld-linux/trimui-brick-development.md">TrimUI Brick / Brick Pro</a></strong><br>SDK, audio/MIDI architecture, apps, известные отказы и test plan.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://motu.com/en-us/products/m-series/"><img src="https://cdn-data.motu.com/django_prod/images/products/2020/01/M2.jpg.1800x1400_q85.jpg" width="155" height="120" alt="Звуковой интерфейс MOTU M2"></a></td><td valign="top"><strong><a href="docs/devices/motu-m2/README.md">MOTU M2</a></strong><br>USB audio и measurement layer.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>
<table width="100%"><tr><td width="176" align="center" valign="middle"><a href="https://monome.org/docs/norns/"><img src="https://monome.org/docs/norns/image/norns-grey.jpeg" width="160" height="107" alt="monome norns с grid-контроллером"></a></td><td valign="top"><strong><a href="docs/ui/norns-patterns.md">monome norns</a></strong><br>Lua, scripts и UI patterns.<img src="assets/spacer.svg" width="2000" height="1" alt=""></td></tr></table>


## Каталог ПО

<!-- BEGIN GENERATED SOFTWARE CATALOG -->
Полный индекс программных проектов, ОС, прошивок, плагинных технологий, движков и скриптов формируется из метаданных карточек.

Каждый проект — карточка одинаковой ширины: слева проверенный тизер (экран, логотип или фото) или ссылка на его первоисточник, справа — практическое назначение, платформа, reuse и карточка с фактами. В репозитории не хранятся чужие изображения без явного права на распространение.

Цветной тег обозначает среду. Подпись рядом — предварительная категория использования; конкретные условия проверяй в карточке источника.

### Desktop, mobile, web и embedded UI

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://motu.com/en-us/products/m-series/"><img src="https://cdn-data.motu.com/django_prod/images/products/2020/01/M2.jpg.1800x1400_q85.jpg" width="154" height="120" alt="Звуковой интерфейс MOTU M2"></a></td>
<td valign="top">
<strong><a href="sources/devices/motu-m2/official-software.md">MOTU M-Series software</a></strong><br>
driver, firmware, audio I/O<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20USB%20Audio-64748b?style=flat" alt="Windows, macOS, USB Audio">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/free-audio/clap#readme"><img src="https://raw.githubusercontent.com/free-audio/clap/main/artwork/clap-full-logo-black.png" width="114" height="120" alt="Логотип CLAP"></a></td>
<td valign="top">
<strong><a href="sources/audio-frameworks/clap.md">CLAP</a></strong><br>
plug-in API<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/juce-framework/JUCE"><img src="https://assets.juce.com/juce/JUCE_banner_github.png" width="160" height="61" alt="Логотип JUCE: цветное колесо и надпись"></a></td>
<td valign="top">
<strong><a href="sources/ui/juce-framework--juce.md">JUCE</a></strong><br>
app/plug-in framework<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/desktop%2C%20mobile%2C%20plug--in%20hosts-64748b?style=flat" alt="desktop, mobile, plug-in hosts">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/iPlug2/iPlug2#readme"><img src="https://raw.githubusercontent.com/iPlug2/iPlug2/HEAD/Dependencies/IGraphics/NanoVG/example/screenshot-02.png" width="160" height="100" alt="Окно примера plug-in на iPlug2"></a></td>
<td valign="top">
<strong><a href="sources/ui/iplug2--iplug2.md">iPlug2</a></strong><br>
app/plug-in framework<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/desktop%2C%20mobile%2C%20web-64748b?style=flat" alt="desktop, mobile, web">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/audio-frameworks/rtaudio.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/audio-frameworks/rtaudio.md">RtAudio</a></strong><br>
audio I/O API<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/steinbergmedia/vstgui#readme"><img src="https://raw.githubusercontent.com/steinbergmedia/vstgui/HEAD/vstgui/doxygen/screenshots/editVST3.png" width="160" height="113" alt="Окно редактора на VSTGUI"></a></td>
<td valign="top">
<strong><a href="sources/ui/steinbergmedia--vstgui.md">VSTGUI</a></strong><br>
plug-in UI toolkit<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/VST%2FAU%2FAAX%20hosts-64748b?style=flat" alt="VST/AU/AAX hosts">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/AudioKit/AudioKitUI"><img src="https://github.com/AudioKit/Cookbook/raw/main/Cookbook/Cookbook/Assets.xcassets/audiokit-icon.imageset/audiokit-icon.png" width="120" height="120" alt="Логотип AudioKit (AK)"></a></td>
<td valign="top">
<strong><a href="sources/ui/audiokit--audiokit-ui.md">AudioKitUI</a></strong><br>
audio UI/visualization<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/iOS%2C%20macOS-64748b?style=flat" alt="iOS, macOS">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/AudioKit/Controls#readme"><img src="https://raw.githubusercontent.com/AudioKit/Controls/HEAD/Sources/Controls/Controls.docc/Resources/demo.png" width="160" height="71" alt="Демо AudioKit Controls: ручки FIL, RES, PAN, VOL, XY pad и клавиатура"></a></td>
<td valign="top">
<strong><a href="sources/ui/audiokit--controls.md">AudioKit Controls</a></strong><br>
Готовые SwiftUI-контролы для музыкального приложения: ручки, слайдеры и XY pad. Полезен как нативный Apple reference, а не как универсальный web-kit.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/SwiftUI%20%2F%20Apple-64748b?style=flat" alt="SwiftUI / Apple">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/ui/cutoff--audio-ui.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/ui/cutoff--audio-ui.md">audio/ui</a></strong><br>
accessible audio controls<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/React%2C%20Vue%2C%20Svelte%2C%20Web-64748b?style=flat" alt="React, Vue, Svelte, Web">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/g200kg/webaudio-controls#readme"><img src="https://raw.githubusercontent.com/g200kg/webaudio-controls/HEAD/img/demo.png" width="160" height="76" alt="Демонстрация webaudio-controls"></a></td>
<td valign="top">
<strong><a href="sources/ui/g200kg--webaudio-controls.md">webaudio-controls</a></strong><br>
audio Web Components<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/browser-64748b?style=flat" alt="browser">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/webaudiomodules/api#readme"><img src="https://raw.githubusercontent.com/webaudiomodules/api/HEAD/docs/typedoc/assets/icons.png" width="140" height="120" alt="Знак Web Audio Modules"></a></td>
<td valign="top">
<strong><a href="sources/ui/webaudiomodules--api.md">Web Audio Modules API</a></strong><br>
browser plug-in API<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Web%20Audio-64748b?style=flat" alt="Web Audio">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ocornut/imgui"><img src="https://user-images.githubusercontent.com/8225057/190203358-6988b846-0686-480e-8663-1311fbd18abd.jpg" width="160" height="89" alt="Демо-окно Dear ImGui поверх игровой сцены"></a></td>
<td valign="top">
<strong><a href="sources/ui/ocornut--imgui.md">Dear ImGui</a></strong><br>
immediate-mode engineering UI<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/C%2B%2B%20desktop%2Ftools-64748b?style=flat" alt="C++ desktop/tools">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/Immediate-Mode-UI/Nuklear"><img src="https://cloud.githubusercontent.com/assets/8057201/13538243/b04acd4c-e249-11e5-8fd2-ad7744a5b446.png" width="160" height="107" alt="Демо-интерфейс Nuklear с красными панелями"></a></td>
<td valign="top">
<strong><a href="sources/ui/immediate-mode-ui--nuklear.md">Nuklear</a></strong><br>
Минималистичный immediate-mode UI на C без тяжёлых зависимостей. Подходит для утилит, прототипов и ограниченных систем, где важны предсказуемые ресурсы.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/C%20%2F%20embedded%2Fdesktop-64748b?style=flat" alt="C / embedded/desktop">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/lvgl/lvgl#readme"><img src="https://raw.githubusercontent.com/lvgl/lvgl/HEAD/demos/keypad_encoder/screenshot1.png" width="160" height="96" alt="Демо-интерфейс LVGL со слайдерами и списком"></a></td>
<td valign="top">
<strong><a href="sources/ui/lvgl--lvgl.md">LVGL</a></strong><br>
Библиотека UI для MCU и дисплеев с ограниченными ресурсами. Важна для интерфейсов прошивок: виджеты, темы, управление памятью и отрисовка на малых экранах.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/MCU%20%2F%20embedded%20display-64748b?style=flat" alt="MCU / embedded display">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.qt.io/qt-for-mcus"><img src="https://www.qt.io/hubfs/Qt-for-MCUs-GUI-two-wheelers-music-black.png" width="160" height="96" alt="Демо-плеер, сделанный на Qt for MCUs"></a></td>
<td valign="top">
<strong><a href="sources/ui/qt--qt-for-mcus.md">Qt for MCUs</a></strong><br>
firmware UI framework<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/MCU%20%2F%20embedded%20display-64748b?style=flat" alt="MCU / embedded display">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://marketplace.juce.com/products/faceplate_ui_designer"><img src="https://api.juce.com/api/v1/images/69831d4b33e43537dc0e576a?v=0" width="120" height="120" alt="Логотип Faceplate"></a></td>
<td valign="top">
<strong><a href="sources/ui/faceplate--github-unavailable.md">Faceplate</a></strong><br>
visual audio-plugin UI designer<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/JUCE%20WebView%20%2F%20desktop-64748b?style=flat" alt="JUCE WebView / desktop">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/devices/elektron/drive--tracker-16-beta.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--tracker-16-beta.md">Tracker 16 beta</a></strong><br>
Note Grid tracker/sequencer (справочный закрытый beta-проект)<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/macOS%20Apple%20Silicon%20%2F%20Bitwig%20Studio%206.1%E2%80%936.1.5-64748b?style=flat" alt="macOS Apple Silicon / Bitwig Studio 6.1–6.1.5">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.8bitcn.com/"><img src="https://raw.githubusercontent.com/TheOrcDev/8bitcn-ui/main/public/og.png" width="160" alt="Ретро-компоненты 8bitcn/ui"></a></td>
<td valign="top">
<strong><a href="sources/ui/theorcdev--8bitcn-ui.md">8bitcn/ui</a></strong><br>
Copy-paste компоненты и blocks: pixel typography, buttons, panels, tabs, sliders, charts, bars, menus и agent guide. Код рассчитан на web/React; для TrimUI переносится как визуальная грамматика и отдельная native-реализация, не как React runtime.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/Web%2FReact%2Fshadcn%3B%20%D0%B0%D0%B4%D0%B0%D0%BF%D1%82%D0%B0%D1%86%D0%B8%D1%8F%20%D0%B2%D0%BE%D0%B7%D0%BC%D0%BE%D0%B6%D0%BD%D0%B0%20%D0%B4%D0%BB%D1%8F%20SDL%2FLVGL%2F%D0%B4%D1%80%D1%83%D0%B3%D0%BE%D0%B3%D0%BE%20native%20UI%20%D0%BD%D0%B0%20TrimUI-64748b?style=flat" alt="Web/React/shadcn; адаптация возможна для SDL/LVGL/другого native UI на TrimUI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://opengame.io/gui"><img src="https://opengame.io/gui" width="160" alt="OpenGame Game UI Database"></a></td>
<td valign="top">
<strong><a href="sources/ui/opengamehq--game-ui-database.md">OpenGame Game UI Database</a></strong><br>
15 112 экранов в 1 574 полных наборах, 29 типов экранов, фильтры по стилю, жанру, платформе и эпохе; есть MCP-сервер, CLI и read-only API. Полезно для анализа HUD, меню, инвентаря, карт и экранных композиций музыкального ПО.<br>
<img src="https://img.shields.io/badge/desktop--ui-2563eb?style=flat" alt="Desktop, mobile, web и embedded UI"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/Web%2FAPI%2FMCP%3B%20%D0%B0%D0%B4%D0%B0%D0%BF%D1%82%D0%B0%D1%86%D0%B8%D1%8F%20%D0%BF%D0%B0%D1%82%D1%82%D0%B5%D1%80%D0%BD%D0%BE%D0%B2%20%D0%B2%D0%BE%D0%B7%D0%BC%D0%BE%D0%B6%D0%BD%D0%B0%20%D0%B4%D0%BB%D1%8F%20SDL%2FLVGL%2Fnative%20UI%20%D0%BD%D0%B0%20TrimUI-64748b?style=flat" alt="Web/API/MCP; адаптация паттернов возможна для SDL/LVGL/native UI на TrimUI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Modular, spatial audio и panel tooling

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/nun4tak/sp4t-vcv-plugin#readme"><img src="https://raw.githubusercontent.com/nun4tak/sp4t-vcv-plugin/HEAD/doc/images/sp4t-modules-20261010.png" width="109" height="120" alt="Модули SP4T для VCV Rack"></a></td>
<td valign="top">
<strong><a href="sources/ui/nun4tak--sp4t-repo.md">SP4T</a></strong><br>
Ambisonics modules/effects<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/VCV%20Rack-64748b?style=flat" alt="VCV Rack">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/leomccormack/Spatial_Audio_Framework#readme"><img src="https://raw.githubusercontent.com/leomccormack/Spatial_Audio_Framework/HEAD/saf.svg" width="160" height="77" alt="Заголовок блок-схемы Spatial Audio Framework"></a></td>
<td valign="top">
<strong><a href="sources/ui/spatial-audio-framework--repo.md">Spatial Audio Framework</a></strong><br>
spatial DSP engine<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/C%20%2F%20desktop%2Fembedded-64748b?style=flat" alt="C / desktop/embedded">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/AriaSalvatrice/AriaModules#readme"><img src="https://raw.githubusercontent.com/AriaSalvatrice/AriaModules/HEAD/doc/collection.jpg" width="160" height="75" alt="Патч в VCV Rack с модулями Aria Salvatrice"></a></td>
<td valign="top">
<strong><a href="sources/ui/ariasalvatrice--aria-modules.md">AriaModules</a></strong><br>
synth/sequencer modules<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/VCV%20Rack-64748b?style=flat" alt="VCV Rack">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://vcvrack.com/"><img src="https://library.vcvrack.com/screenshots/200/SynthesisTechnology/E370.webp" width="160" height="75" alt="Модуль Synthesis Technology E370 в VCV Rack"></a></td>
<td valign="top">
<strong><a href="sources/ui/vcvrack--license.md">VCV Rack</a></strong><br>
modular host/SDK<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://library.vcvrack.com/"><img src="https://library.vcvrack.com/screenshots/100/DeadAir/AudioCue.webp" width="152" height="120" alt="Панель модуля AUDIO CUE из VCV Component Library"></a></td>
<td valign="top">
<strong><a href="sources/ui/vcvrack--component-library.md">VCV Component Library</a></strong><br>
UI assets/components<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/VCV%20Rack%2FSVG-64748b?style=flat" alt="VCV Rack/SVG">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/gabriel-roth/vcv-panel-gen#readme"><img src="https://raw.githubusercontent.com/gabriel-roth/vcv-panel-gen/HEAD/tests/fixtures/robotboy/reference/Loooop.svg" width="160" height="106" alt="Сгенерированные панели Eurorack: LOGOLOOP"></a></td>
<td valign="top">
<strong><a href="sources/ui/gabriel-roth--vcv-panel-gen.md">vcv-panel-gen</a></strong><br>
panel generator<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/Web%2FSVG%2FVCV-64748b?style=flat" alt="Web/SVG/VCV">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ratpi-studio/Eurorack-Panel-Designer#readme"><img src="https://raw.githubusercontent.com/ratpi-studio/Eurorack-Panel-Designer/HEAD/public/images/og.png" width="160" height="84" alt="Карточка Eurorack Panel Designer с местами под ручки"></a></td>
<td valign="top">
<strong><a href="sources/ui/ratpi--eurorack-panel-designer.md">Eurorack Panel Designer</a></strong><br>
panel generator<br>
<img src="https://img.shields.io/badge/modular--spatial-2563eb?style=flat" alt="Modular, spatial audio и panel tooling"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/Web%2FSVG-64748b?style=flat" alt="Web/SVG">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Elektron Digitone II и Digi

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-hero-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/official-digitone-ii-docs.md">Digitone II OS</a></strong><br>
official firmware/OS<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/angellinares/dn2_firmware_explore#readme"><img src="https://raw.githubusercontent.com/angellinares/dn2_firmware_explore/HEAD/docs/img/mod-logo-concept.png" width="160" height="80" alt="Пиксельная иллюстрация проекта dnfw"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/angellinares--dn2-firmware-explore.md">dn2_firmware_explore / dnfw</a></strong><br>
firmware toolchain/patcher<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.11%2B-64748b?style=flat" alt="Digitone II OS 1.11+">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/angellinares/dn2_firmware_explore#readme"><img src="https://raw.githubusercontent.com/angellinares/dn2_firmware_explore/HEAD/docs/img/wr-demo-player/hero-desktop.png" width="160" height="70" alt="Страница документации dnfw: раздел Waverider"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/angellinares--dn2-firmware-explore-site.md">Digitone II Mods browser tools</a></strong><br>
local firmware utilities<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/browser-64748b?style=flat" alt="browser">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/complex-ping/overtone#readme"><img src="https://raw.githubusercontent.com/complex-ping/overtone/HEAD/docs/img/sophie-1.png" width="160" height="80" alt="Страница синтезатора Overtone на экране Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/complex-ping--overtone.md">Overtone 1.6</a></strong><br>
custom firmware: synths, effects, sequencing<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.12-64748b?style=flat" alt="Digitone II OS 1.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/complex-ping/overtone#readme"><img src="https://raw.githubusercontent.com/complex-ping/overtone/HEAD/docs/img/md-1.png" width="160" height="80" alt="Страница параметров Overtone: PITCH, DEC, RMP, ADEC"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/complex-ping--overtone-site.md">Overtone Builder</a></strong><br>
local firmware builder<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/browser-64748b?style=flat" alt="browser">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/naturarum/dn2-cfw#readme"><img src="https://raw.githubusercontent.com/naturarum/dn2-cfw/HEAD/docs/images/patcher-0.3.0-done.png" width="160" height="117" alt="Экран патчера dn2-cfw"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/naturarum--dn2-cfw.md">Digiwerk / dn2-cfw</a></strong><br>
custom firmware/DSP patches<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/nzimas/digirust#readme"><img src="https://raw.githubusercontent.com/nzimas/digirust/HEAD/web/assets/apps/vascular/artwork.jpg" width="160" height="78" alt="Редактор узлов digirust"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/nzimas--digirust.md">digirust</a></strong><br>
firmware research/patcher<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.12-64748b?style=flat" alt="Digitone II OS 1.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/elekloader/elekloader#readme"><img src="https://raw.githubusercontent.com/elekloader/elekloader/HEAD/docs/img/dn-modmenu-grid.png" width="160" height="80" alt="Меню Elekloader с плитками TABLES, SYNTH, DIED THO и NOTES"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/elekloader--elekloader.md">Elekloader</a></strong><br>
mod loader/device cores<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digi%20devices%2C%20experimental%20DN2-64748b?style=flat" alt="Digi devices, experimental DN2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_(2017-01-19_14.12.52_by_Pete_Brown_@_Flickr_32038286460).jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_%282017-01-19_14.12.52_by_Pete_Brown_%40_Flickr_32038286460%29.jpg/960px-Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_%282017-01-19_14.12.52_by_Pete_Brown_%40_Flickr_32038286460%29.jpg" width="160" height="107" alt="Elektron Digitakt на выставке NAMM 2017"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/elekloader--digiemu.md">digiemu</a></strong><br>
firmware emulator/headless checker<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/Digitakt%2FDigitone%20mk1%2C%20Models-64748b?style=flat" alt="Digitakt/Digitone mk1, Models">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ElekLabs/digikit#readme"><img src="https://raw.githubusercontent.com/ElekLabs/digikit/HEAD/docs/images/workbench-emulator-thumb.png" width="160" height="100" alt="Окно эмулятора digikit с Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/eleklabs--digikit.md">ElekLabs/digikit</a></strong><br>
stock firmware emulator/UI capture<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II%20OS%201.12-64748b?style=flat" alt="Digitone II OS 1.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/zooloo303/digi-roll#readme"><img src="https://raw.githubusercontent.com/zooloo303/digi-roll/HEAD/studio/screenshots/drum-steps-0.6.1.png" width="160" height="103" alt="Секвенсор digi-roll"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/zooloo303--digi-roll.md">digi-roll</a></strong><br>
pattern/SysEx research tools<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-machines-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/xrcstrecords--syxgrid-digitone-ii.md">SyxGrid Digitone II</a></strong><br>
project/preset/pattern editor<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Web%20MIDI%20%2F%20Digitone%20II-64748b?style=flat" alt="Web MIDI / Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/christofmuc/KnobKraft-orm#readme"><img src="https://raw.githubusercontent.com/christofmuc/KnobKraft-orm/HEAD/docs/youtube-screenshot.PNG" width="160" height="90" alt="Главное окно KnobKraft Orm"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/christofmuc--knobkraft-orm.md">KnobKraft Orm</a></strong><br>
SysEx librarian<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/desktop%20%2F%20MIDI%20devices-64748b?style=flat" alt="desktop / MIDI devices">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-filters-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/prestonjames3--dn2-preset-manager.md">DN2 Preset Manager</a></strong><br>
preset librarian/editor<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II-64748b?style=flat" alt="Digitone II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/devices/elektron/d-huck--libdigitone.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/d-huck--libdigitone.md">libdigitone</a></strong><br>
SysEx parser/library<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Python%20%2F%20Digitone%20mk1-64748b?style=flat" alt="Python / Digitone mk1">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-fx-600x337.avif" width="160" height="90" alt="Экран Digitone II со страницей эффектов DIGI DELAY FX"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/pencilresearch--midi.md">Pencil Research MIDI map</a></strong><br>
CC/NRPN data/tooling<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II%20%2F%20MIDI-64748b?style=flat" alt="Digitone II / MIDI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Digitakt_II.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Digitakt_II.jpg/960px-Digitakt_II.jpg" width="160" height="120" alt="Elektron Digitakt II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/armio--dn2-dt2-firmware-research.md">DN2/DT2 firmware research tools</a></strong><br>
firmware/USB/storage research<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Digitone%20II%2C%20Digitakt%20II-64748b?style=flat" alt="Digitone II, Digitakt II">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-machines-600x337.avif" width="160" height="90" alt="Elektron Digitone II"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--digitone-ii-lxr02-engines.md">DN2 LXR-02 Engines v1.0</a></strong><br>
неофициальная firmware: четыре drum machines<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/Digitone%20II%3B%20%D0%B7%D0%B0%D1%8F%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F%20%D0%B1%D0%B0%D0%B7%D0%B0%20OS%201.10E-64748b?style=flat" alt="Digitone II; заявленная база OS 1.10E">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.elektron.se/explore/digitone-ii"><img src="https://www.elektron.se/media/2024/10/Digitone-II-fx-600x337.avif" width="160" height="90" alt="Экран Digitone II со страницей эффектов DIGI DELAY FX"></a></td>
<td valign="top">
<strong><a href="sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md">DN2 Song Mode Augmented</a></strong><br>
экспериментальная firmware: расширения Song Mode<br>
<img src="https://img.shields.io/badge/elektron-2563eb?style=flat" alt="Elektron Digitone II и Digi"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/Digitone%20II%3B%20%D0%B7%D0%B0%D1%8F%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F%20%D0%B1%D0%B0%D0%B7%D0%B0%20OS%201.10E-64748b?style=flat" alt="Digitone II; заявленная база OS 1.10E">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Roland SP-404MKII

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/official-sp-404mkii-docs.md">SP-404MKII System Program</a></strong><br>
official firmware<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/klangfeld-labs/doom-os#readme"><img src="https://raw.githubusercontent.com/klangfeld-labs/doom-os/HEAD/manual/img/doomos-ctrl-cheatsheet.png" width="160" height="90" alt="Экран DOOM OS: редактирование нот"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/klangfeld-labs--doom-os.md">DOOM OS</a></strong><br>
custom OS: sequencer, instruments, automation<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/SP--404MKII%205.52%20base-64748b?style=flat" alt="SP-404MKII 5.52 base">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/tracelistener/SP-ETC#readme"><img src="https://raw.githubusercontent.com/tracelistener/SP-ETC/HEAD/manual/img/doomos-ctrl-cheatsheet.png" width="160" height="90" alt="Главный экран SP-ETC"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/tracelistener--sp-etc.md">SP-ETC</a></strong><br>
sound generator, synth kits, MIDI<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/SP--404MKII%20%2F%20DOOM%20OS-64748b?style=flat" alt="SP-404MKII / DOOM OS">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/danielmcc123/doom-os-midi-conductor#readme"><img src="https://raw.githubusercontent.com/danielmcc123/doom-os-midi-conductor/HEAD/images/ccmap-range.png" width="160" height="84" alt="Таблица CC MAP в MIDI Conductor"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/danielmcc123--doom-os-midi-conductor.md">MIDI Conductor</a></strong><br>
MIDI sequencer/controller firmware<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://freakierfirmware.com/sp-404mk2/"><img src="https://freakierfirmware.com/og/sp404.jpg" width="160" height="84" alt="Roland SP-404MKII с прошивкой Side-Piece"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/freakier-firmware--side-piece.md">Side-Piece</a></strong><br>
effects/LFO/Euclidean firmware layer<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_4.jpg" width="160" height="90" alt="Пэды SP-404MKII крупным планом"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/littletools404--404busdriver.md">404busdriver</a></strong><br>
FX-bus Web MIDI controller<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/browser%20%2F%20SP--404MKII-64748b?style=flat" alt="browser / SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/pauldavisf/sp404-pattern-exporter#readme"><img src="https://raw.githubusercontent.com/pauldavisf/sp404-pattern-exporter/HEAD/docs/screenshots/interface-en.png" width="141" height="120" alt="Интерфейс SP404 Pattern Exporter"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/pauldavisf--sp404-pattern-exporter.md">SP404 Pattern Exporter</a></strong><br>
pattern/stem exporter<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Windows%2C%20macOS%20%2F%20USB-64748b?style=flat" alt="Windows, macOS / USB">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/moahbeatlab/404tui#readme"><img src="https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/pc-pads.png" width="160" height="94" alt="Интерфейс 404tui с пэдами"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/moahbeatlab--404tui.md">404tui</a></strong><br>
project editor, sequencer, sampler tools, replay<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/desktop%2C%20browser%2C%20R36S%20%2F%20USB-64748b?style=flat" alt="desktop, browser, R36S / USB">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/products/sp-404mk2/images/sp-404mk2_section_1.jpg" width="160" height="120" alt="Roland SP-404MKII"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/sp404community--sp-404mk2-shortcuts.md">SP-404MK2 Shortcuts</a></strong><br>
manual parser/JSON/translation scripts<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Python%2FWeb-64748b?style=flat" alt="Python/Web">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.roland.com/global/products/sp-404mk2/"><img src="https://static.roland.com/assets/images/products/gallery/sp-404mkii_angle_left_waveform_gal.jpg" width="126" height="120" alt="Roland SP-404MKII под углом"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/mudb0y--tallfree.md">Tallfree</a></strong><br>
screen reader, hooks, engine/QEMU tools<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/SP--404MKII-64748b?style=flat" alt="SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/iare-digital/open404#readme"><img src="https://raw.githubusercontent.com/iare-digital/open404/HEAD/docs/assets/social-preview.jpg" width="160" height="80" alt="Заставка open404"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/iare-digital--open404.md">open404</a></strong><br>
USB protocol, backup and format toolkit<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/desktop%20%2F%20SP--404MKII-64748b?style=flat" alt="desktop / SP-404MKII">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/nickpetty/dm-404#readme"><img src="https://raw.githubusercontent.com/nickpetty/dm-404/HEAD/frontend/Resources/icon.png" width="120" height="120" alt="Логотип dm-404"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/nickpetty--dm-404.md">dm-404</a></strong><br>
firmware emulator and VST3 link<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/QEMU%2C%20desktop%2C%20DAW-64748b?style=flat" alt="QEMU, desktop, DAW">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/irpina/Sampson-Sample-Manager#readme"><img src="https://raw.githubusercontent.com/irpina/Sampson-Sample-Manager/HEAD/ui/sampsontransparent2.png" width="160" height="32" alt="Интерфейс Sampson Sample Manager"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/irpina--sampson-sample-manager.md">Sampson Sample Manager</a></strong><br>
sample manager/converter<br>
<img src="https://img.shields.io/badge/roland-2563eb?style=flat" alt="Roland SP-404MKII"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/desktop%20%2F%20SP--404MKII%2C%20MPC-64748b?style=flat" alt="desktop / SP-404MKII, MPC">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Akai MPC

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-one-g2/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F208c8c6116d14dee82ae199622f88981?format=webp&amp;width=2000" width="160" height="91" alt="Akai MPC One G2"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/official-mpc-one-g2-docs.md">MPC OS</a></strong><br>
official OS/firmware<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/MPC%20One%20G2%20%D0%B8%20MPC%20standalone-64748b?style=flat" alt="MPC One G2 и MPC standalone">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/inmusic-software/mpc-plugin-builder-sdk#readme"><img src="https://raw.githubusercontent.com/inmusic-software/mpc-plugin-builder-sdk/HEAD/ui-kit/preview.png" width="160" height="102" alt="Интерфейс plug-in из MPC Plugin Builder SDK"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/inmusic-software--mpc-plugin-builder-sdk.md">MPC Plugin Builder SDK</a></strong><br>
instrument/effect SDK, host simulator и agent skills<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/MPC%20OS%2C%20ARM%2C%20desktop%20host-64748b?style=flat" alt="MPC OS, ARM, desktop host">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/keremimo/melodee-sample#readme"><img src="https://raw.githubusercontent.com/keremimo/melodee-sample/HEAD/docs/images/guide/screen.png" width="160" height="80" alt="Melodee: окно с волной и MPC Sample"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/keremimo--melodee-sample.md">Melodee</a></strong><br>
groovebox, sampler, synth/plug-in host, sequencer<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/MPC%20Sample%201.3.0.12-64748b?style=flat" alt="MPC Sample 1.3.0.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-sample/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F86d60514dd804e7f85c5c03a7c03aed1?format=webp" width="160" height="90" alt="Akai MPC Sample сверху"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/snarebes--sampqol-os.md">SampQOL OS</a></strong><br>
SD-card OS/QOL mod, sampler/sequencer/mixer<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/MPC%20Sample%201.3.0.12-64748b?style=flat" alt="MPC Sample 1.3.0.12">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ioma8/mpc-minimod"><img src="https://img.youtube.com/vi/bnnkfryecPY/maxresdefault.jpg" width="160" height="90" alt="MPC Sample на столе с экраном AutoTrim из MiniMod"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/ioma8--mpc-minimod.md">MiniMod</a></strong><br>
Rust mod, DSP/sample utility, converter/research<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/MPC%20Sample-64748b?style=flat" alt="MPC Sample">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/jazzyrhythmer/mpc-sample-rhythmer-os#readme"><img src="https://raw.githubusercontent.com/jazzyrhythmer/mpc-sample-rhythmer-os/HEAD/assets/preview/your-first-groove-v4.jpg" width="160" height="90" alt="Экран создания грува в Rhythmer OS"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md">Rhythmer OS</a></strong><br>
groovebox, synth/sampler engines, generative sequencing<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/MPC%20Sample-64748b?style=flat" alt="MPC Sample">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.akaipro.com/mpc-one-g2/"><img src="https://cdn.builder.io/api/v1/image/assets%2F47c5d023e7b3451a86ac03602c65dce8%2F59e18b538c224434bd7aac3059d607db?format=webp" width="160" height="80" alt="Akai MPC One G2 с подсвеченными пэдами"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/fannon--mpc-one-g2-qfg-bitwig-controller.md">MPC One G2 Bitwig controller</a></strong><br>
DAW controller script<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Bitwig%20%2F%20JavaScript%20%2F%20MPC%20One%20G2-64748b?style=flat" alt="Bitwig / JavaScript / MPC One G2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/TheKikGen/MPC-LiveXplore"><img src="https://img.youtube.com/vi/Dc77jStsER8/0.jpg" width="160" height="120" alt="Akai MPC в роли контроллера Mac"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/thekikgen--mpc-livexplore.md">MPC-LiveXplore</a></strong><br>
firmware/Linux exploration utilities<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/MPC%20Live%2FX%2FForce%2FOne-64748b?style=flat" alt="MPC Live/X/Force/One">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/TheKikGen/MPCLiveXplore-libs"><img src="https://img.youtube.com/vi/Dc77jStsER8/0.jpg" width="160" height="120" alt="Akai MPC в роли контроллера Mac"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/thekikgen--mpclivexplore-libs.md">MPCLiveXplore-libs</a></strong><br>
MIDI/ALSA/LD_PRELOAD research tools<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/MPC%20standalone%20Linux-64748b?style=flat" alt="MPC standalone Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/liotier/AkaiMPC#readme"><img src="https://raw.githubusercontent.com/liotier/AkaiMPC/HEAD/AkaiMPCChordProgressionFinder/20250821%20MPC%20One%20on%20chair%20-%20web%20sized.jpg" width="153" height="120" alt="Akai MPC с подсвеченными пэдами"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/liotier--akaimpc.md">AkaiMPC</a></strong><br>
progression/project parser/generator<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/MPC%20family%20%2F%20Python-64748b?style=flat" alt="MPC family / Python">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kurtjcu/MPC-project-file-definitions#readme"><img src="https://raw.githubusercontent.com/kurtjcu/MPC-project-file-definitions/HEAD/resources/Drum%20track%20with%20automation.png" width="160" height="76" alt="Схема таймлайна проекта MPC"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/kurtjcu--mpc-project-file-definitions.md">MPC project definitions</a></strong><br>
XPJ format definitions/analysis<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/MPC%20OS%203.7%2B-64748b?style=flat" alt="MPC OS 3.7+">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Akai_MPC2000XL.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/39/Akai_MPC2000XL.jpg/960px-Akai_MPC2000XL.jpg" width="160" height="102" alt="Akai MPC2000XL с наушниками"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/p3r7--mpc-tools.md">mpc-tools</a></strong><br>
CLI and Kaitai format tools<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/MPC2000XL%20formats-64748b?style=flat" alt="MPC2000XL formats">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:MPC_3000_Limited_Edition_(crop).jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/MPC_3000_Limited_Edition_%28crop%29.jpg/960px-MPC_3000_Limited_Edition_%28crop%29.jpg" width="125" height="120" alt="Akai MPC3000 Limited Edition"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/akai-preservation-society--open-akai-research.md">open-akai-research</a></strong><br>
ROM/storage/format research tools<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/vintage%20MPC%2FS--series-64748b?style=flat" alt="vintage MPC/S-series">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/open-mpc/mpc-vst-plugins/blob/main/docs/SKIN_STUDIO.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/devices/akai/open-mpc--mpc-vst-plugins.md">Open MPC Skin Studio</a></strong><br>
редактор нативных экранных скинов, SVG и Q-Links<br>
<img src="https://img.shields.io/badge/akai-2563eb?style=flat" alt="Akai MPC"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/MPC%20touchscreen%20%2F%20desktop%20design%20editor-64748b?style=flat" alt="MPC touchscreen / desktop design editor">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### Handheld Linux, Android и appliance OS

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://commons.wikimedia.org/wiki/File:Android_robot_head.png"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Android_robot_head.png/960px-Android_robot_head.png" width="160" height="90" alt="Логотип Android"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/android--audio-input.md">Android audio stack</a></strong><br>
OS/audio input API<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/Android%20handhelds-64748b?style=flat" alt="Android handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/christianhaitian/arkos#readme"><img src="https://raw.githubusercontent.com/christianhaitian/arkos/HEAD/pics/logo.png" width="160" height="120" alt="Заставка ArkOS на экране handheld"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/arkos--repo.md">ArkOS</a></strong><br>
handheld Linux OS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/Anbernic%2FRK%20handhelds-64748b?style=flat" alt="Anbernic/RK handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/christianhaitian/dArkOS#readme"><img src="https://raw.githubusercontent.com/christianhaitian/dArkOS/HEAD/logos/unrotated/dArkos503.png" width="160" height="91" alt="Загрузочный логотип dArkOS"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/darkos--build-rg353v.md">dArkOS</a></strong><br>
handheld Linux OS/build<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/RG353V-64748b?style=flat" alt="RG353V">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://rocknix.org/"><img src="https://raw.githubusercontent.com/ROCKNIX/distribution/next/distributions/ROCKNIX/logos/rocknix-logo.png" width="160" height="28" alt="Логотип ROCKNIX"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/rocknix--rg353.md">ROCKNIX</a></strong><br>
mainline-oriented handheld OS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/RG353%20family-64748b?style=flat" alt="RG353 family">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://knulli.org/"><img src="https://raw.githubusercontent.com/knulli-cfw/knulli.org/HEAD/docs/_inc/images/logo-knulli.png" width="134" height="120" alt="Логотип KNULLI со стрекозой"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/knulli--supported-devices.md">KNULLI</a></strong><br>
handheld Linux OS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/TrimUI%2FAnbernic%20%D0%B8%20%D0%B4%D1%80%D1%83%D0%B3%D0%B8%D0%B5-64748b?style=flat" alt="TrimUI/Anbernic и другие">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/LoveRetro/NextUI#readme"><img src="https://raw.githubusercontent.com/LoveRetro/NextUI/HEAD/github/logo_outline.png" width="120" height="120" alt="Логотип NextUI"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/nextui--issue-891-midi-as-dac.md">NextUI</a></strong><br>
handheld OS/runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/TrimUI%20devices-64748b?style=flat" alt="TrimUI devices">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/Zero-Labs-CFW/MinUI-Zero#readme"><img src="https://raw.githubusercontent.com/Zero-Labs-CFW/MinUI-Zero/HEAD/docs/img/brickpro-focus-boxart.png" width="160" height="120" alt="Меню MinUI-Zero: Recently Played"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/minui-zero--audio-latency.md">MinUI-Zero</a></strong><br>
handheld OS/runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/constrained%20handhelds-64748b?style=flat" alt="constrained handhelds">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/spruceUI/spruceOS#readme"><img src="https://github.com/user-attachments/assets/ee3ce8fa-87f2-455a-adf6-c071f7ce4e7a" width="120" height="120" alt="Логотип spruceOS"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/spruceos--issue-1616-audio-noise.md">spruceOS</a></strong><br>
handheld OS/runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20Pro-64748b?style=flat" alt="TrimUI Brick Pro">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ericreinsmidt/TortOS-Installer#readme"><img src="https://raw.githubusercontent.com/ericreinsmidt/TortOS-Installer/HEAD/ui/mark.svg" width="160" height="86" alt="Логотип TortOS"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/tortos--installer.md">TortOS / Installer</a></strong><br>
Buildroot OS and installer<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/bomba5/turborelic-public"><img src="https://raw.githubusercontent.com/bomba5/turborelic-public/HEAD/assets/images/screenshots/deck-streaming-menu.png" width="119" height="120" alt="Постер TurboRelic: handheld с заставкой"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--turborelic-yocto.md">TurboRelic / Yocto</a></strong><br>
custom Linux distribution<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/RG353V-64748b?style=flat" alt="RG353V">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kek/nerves_system_rg40xxv#readme"><img src="https://raw.githubusercontent.com/kek/nerves_system_rg40xxv/HEAD/assets/bootlogo/bootlogo.png" width="160" height="35" alt="Логотип системы Nerves: Linux, Erlang, Elixir и Nerves"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/nerves--rg40xxv.md">Nerves image</a></strong><br>
appliance Linux/BEAM runtime<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/RG40XX%20V-64748b?style=flat" alt="RG40XX V">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/code-beans/handkit#readme"><img src="https://raw.githubusercontent.com/code-beans/handkit/HEAD/docs/images/demo-gles.png" width="160" height="120" alt="Демонстрация Handkit на устройстве"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/handkit--repo.md">Handkit</a></strong><br>
SDK/toolchain/packaging<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/Brick%20Pro%2FNextUI%2C%20ARM64-64748b?style=flat" alt="Brick Pro/NextUI, ARM64">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/brickworldhub/brickworldhub.github.io#readme"><img src="https://raw.githubusercontent.com/brickworldhub/brickworldhub.github.io/HEAD/trimui-brick-colours.jpg" width="160" height="120" alt="Три handheld TrimUI Brick разных цветов"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/brickworld--github.md">BrickWorld suite</a></strong><br>
BrickSampler, BrickLooper, BrickTape, BrickFX, BrickAmbientFX<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20KNULLI-64748b?style=flat" alt="TrimUI Brick / KNULLI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&amp;width=800" width="120" height="120" alt="TrimUI Brick"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/grainbrick--2.0-release.md">GrainBrick 2.0</a></strong><br>
granular sampler/synth/groovebox<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/TrimUI%20Brick%2C%20RG40XXV%20%2F%20KNULLI-64748b?style=flat" alt="TrimUI Brick, RG40XXV / KNULLI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/paiheulevrai/Choochootracker#readme"><img src="https://raw.githubusercontent.com/paiheulevrai/Choochootracker/HEAD/tracker/packaging/portmaster/screenshot.png" width="160" height="120" alt="Экран ChooChooTracker"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/choochootracker--manual.md">ChooChooTracker</a></strong><br>
tracker/sampler/recorder<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/handheld%20Linux%20%2F%20SDL-64748b?style=flat" alt="handheld Linux / SDL">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/Philip-Bos/echofield-r36s#readme"><img src="https://raw.githubusercontent.com/Philip-Bos/echofield-r36s/HEAD/docs/img/screens/edit-sample.png" width="160" height="120" alt="Экран редактирования сэмпла ECHOFIELD"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/echofield--readme.md">ECHOFIELD</a></strong><br>
granular sampler/effect<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/R36S%20%2F%20SDL2%2FALSA-64748b?style=flat" alt="R36S / SDL2/ALSA">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kidbee85-beep/TrackWerk#readme"><img src="https://raw.githubusercontent.com/kidbee85-beep/TrackWerk/HEAD/docs/site/assets/screens/scene-39.png" width="160" height="120" alt="Экран TrackWerk"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trackwerk--readme.md">TrackWerk</a></strong><br>
multitrack workstation<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/KNULLI%2FAndroid%20targets-64748b?style=flat" alt="KNULLI/Android targets">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/FrostMiKu/pocket-synth#readme"><img src="https://raw.githubusercontent.com/FrostMiKu/pocket-synth/HEAD/docs/drums.png" width="160" height="120" alt="Секвенсор Pocket Synth"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/pocket-synth--readme.md">Pocket Synth</a></strong><br>
synthesizer<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/R36S%20%2F%20SDL2-64748b?style=flat" alt="R36S / SDL2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/boorch/euclidtrack-pak#readme"><img src="https://raw.githubusercontent.com/boorch/euclidtrack-pak/main/.github/screenshots/03.png" width="160" height="120" alt="Секвенсор EUCLIDTRACK"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/euclidtrack--repo.md">EUCLIDTRACK</a></strong><br>
synth/sequencer/groovebox<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20Pro-64748b?style=flat" alt="TrimUI Brick Pro">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/boorch/polybrik-public#readme"><img src="https://raw.githubusercontent.com/boorch/polybrik-public/HEAD/platforms/sdl/golden/config.png" width="160" height="96" alt="Файловый браузер PolyBrik"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/polybrik--repo.md">PolyBrik</a></strong><br>
tracker/synth/sample workstation<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/Brick%20Pro%20%2F%20NextUI-64748b?style=flat" alt="Brick Pro / NextUI">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/platforms/handheld-linux/m8tape--repo.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/m8tape--repo.md">M8Tape</a></strong><br>
multichannel recorder<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/handheld%20Linux-64748b?style=flat" alt="handheld Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://www.reddit.com/r/trimui/comments/1xq2z3j/"><img src="https://i.ytimg.com/vi/3xFsfMdAo3o/maxresdefault.jpg" width="160" height="90" alt="Handheld с грид-интерфейсом OZMA"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--ozma-groovebox.md">OZMA</a></strong><br>
pocket groovebox/sequencer<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/platforms/handheld-linux/reddit--retrohub-brick.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--retrohub-brick.md">RetroHub</a></strong><br>
launcher/toolbox<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/duyquang6/truepod#readme"><img src="https://raw.githubusercontent.com/duyquang6/truepod/HEAD/media/wifi-sync.jpg" width="90" height="120" alt="Экран TruePOD с синхронизацией по Wi-Fi"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/reddit--truepod-brick-pro-usb-dac.md">TruePOD</a></strong><br>
music player / USB DAC utility<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20Pro-64748b?style=flat" alt="TrimUI Brick Pro">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&amp;width=800" width="120" height="120" alt="TrimUI Brick"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trimui--resources.md">TrimUI Brick Resources / brickio</a></strong><br>
device integration/scripts<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://trimui.com/pages/trimui-brick"><img src="https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&amp;width=800" width="120" height="120" alt="TrimUI Brick"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/trimui-fixes--usb-dac.md">trimui-fixes</a></strong><br>
USB audio routing scripts<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A2%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-555555?style=flat" alt="Только для изучения"> <img src="https://img.shields.io/badge/TrimUI%20Brick-64748b?style=flat" alt="TrimUI Brick">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/moahbeatlab/404tui#readme"><img src="https://raw.githubusercontent.com/moahbeatlab/404tui/HEAD/docs/img/handheld-pads.png" width="160" height="120" alt="404tui на handheld с pad-интерфейсом"></a></td>
<td valign="top">
<strong><a href="sources/devices/roland/moahbeatlab--404tui.md">404tui / sp404h</a></strong><br>
SP-404 editor/sequencer frontend<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS-64748b?style=flat" alt="R36S / ArkOS">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/archr-linux/Arch-R#readme"><img src="https://raw.githubusercontent.com/archr-linux/Arch-R/HEAD/distributions/ArchR/splash/splash-1080.png" width="160" height="90" alt="Загрузочный логотип Arch R"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--arch-r.md">Arch R</a></strong><br>
ОС и build tooling<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/R36S%20%2F%20Arch%20Linux%20ARM-64748b?style=flat" alt="R36S / Arch Linux ARM">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/lcdyk0517/arkos4clone#readme"><img src="https://raw.githubusercontent.com/lcdyk0517/arkos4clone/HEAD/rootfs/dArkOS/opt/kodi/share/kodi/addons/skin.estuary/resources/screenshot-01.jpg" width="160" height="90" alt="Лаунчер ArkOS4Clone с сеткой игр"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--arkos4clone.md">ArkOS4Clone</a></strong><br>
инструменты DTB и портирования<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/%D0%BA%D0%BB%D0%BE%D0%BD%D1%8B%20R36S%20%2F%20Linux-64748b?style=flat" alt="клоны R36S / Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/southoz/dArkOSRE-R36#readme"><img src="https://raw.githubusercontent.com/southoz/dArkOSRE-R36/HEAD/files/ROOTFS/opt/kodi/share/kodi/addons/pvr.plutotv/resources/screenshots/screenshot-02.jpg" width="160" height="90" alt="Меню dArkOSRE-R36 с загрузочным логотипом"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--darkosre.md">dArkOSRE-R36</a></strong><br>
прошивка и матрица ревизий<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/R36S%20%D0%B8%20%D0%BA%D0%BB%D0%BE%D0%BD%D1%8B-64748b?style=flat" alt="R36S и клоны">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="Тизер пока не найден"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--pocketsynth-harmonicsystems.md">PocketSynth (Harmonic Systems)</a></strong><br>
сэмплерный синтезатор и USB-MIDI мост<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS%20%2F%20Godot%203.5-64748b?style=flat" alt="R36S / ArkOS / Godot 3.5">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/dov/r36s-programming#readme"><img src="https://raw.githubusercontent.com/dov/r36s-programming/HEAD/images/sdl-screenshot.png" width="160" height="120" alt="SDL-пример на R36S"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--programming.md">Programming the R36S</a></strong><br>
руководство и примеры SDL2/ALSA<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS--%D0%BF%D0%BE%D0%B4%D0%BE%D0%B1%D0%BD%D1%8B%D0%B9%20Linux-64748b?style=flat" alt="R36S / ArkOS-подобный Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/willbearfruits/r36s-rhythm#readme"><img src="https://raw.githubusercontent.com/willbearfruits/r36s-rhythm/HEAD/docs/img/pattern.png" width="160" height="120" alt="Экран паттерна RHYTHM"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/r36s--rhythm.md">RHYTHM</a></strong><br>
драм-машина и сэмплер<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/R36S%20%2F%20ArkOS%20%2F%20Linux-64748b?style=flat" alt="R36S / ArkOS / Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ericreinsmidt/TortOS#readme"><img src="https://raw.githubusercontent.com/ericreinsmidt/TortOS/HEAD/res/readme/turtle.png" width="160" height="117" alt="Логотип TortOS"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/tortos--repo.md">TortOS</a></strong><br>
Минимальная игровая Linux-ОС с музыкальным плеером Muse; загрузка с microSD<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Brick%20Hammer%20%2F%20GKD%20Pixel%202-64748b?style=flat" alt="TrimUI Brick / Brick Hammer / GKD Pixel 2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/ericreinsmidt/plastron#readme"><img src="https://raw.githubusercontent.com/ericreinsmidt/plastron/HEAD/docs/plastron-card.png" width="160" height="80" alt="Логотип plastron: A minimal Linux for handhelds"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/plastron--repo.md">plastron</a></strong><br>
Buildroot Linux: загрузчик, ядро, аппаратная база TortOS и ChaOS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Brick%20Hammer%20%2F%20GKD%20Pixel%202-64748b?style=flat" alt="TrimUI Brick / Brick Hammer / GKD Pixel 2">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/SkyWalker541/ChaOS#readme"><img src="https://raw.githubusercontent.com/SkyWalker541/ChaOS/HEAD/res/logo/splash.png" width="160" height="120" alt="Логотип ChaOS"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/chaos--repo.md">ChaOS</a></strong><br>
Расширение TortOS: PortMaster, PICO-8 и дополнительные игровые сервисы<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Brick%20Hammer-64748b?style=flat" alt="TrimUI Brick / Brick Hammer">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/spruceUI/spruceOS#readme"><img src="https://raw.githubusercontent.com/spruceUI/spruceOS/HEAD/App/BootLogo/Imgs/GBA%20Health%20Safety%20720x480.png" width="160" height="107" alt="Загрузочный экран spruceOS с предупреждением о здоровье и безопасности"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/spruceos--repo.md">spruceOS</a></strong><br>
Python/PyUI интерфейс, сервисы и приложения для Linux-базы oakMOSS<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%28%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20oakMOSS%29%20%D0%B8%20%D0%B4%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20handheld-64748b?style=flat" alt="TrimUI Brick (через oakMOSS) и другие handheld">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/spruceUI/oakMOSS#readme"><img src="https://raw.githubusercontent.com/spruceUI/oakMOSS/HEAD/assets/spruce-tree.png" width="69" height="120" alt="Контурный логотип oakMOSS"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/oakmoss--repo.md">oakMOSS</a></strong><br>
Минимальный Linux с ядром и драйверами для запуска spruceOS на Brick<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A1%D0%BC%D0%B5%D1%88%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D0%BB%D0%B8%20%D0%BE%D1%81%D0%BE%D0%B1%D1%8B%D0%B5%20%D1%83%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F-555555?style=flat" alt="Смешанные или особые условия"> <img src="https://img.shields.io/badge/TrimUI%20Brick%20%2F%20Allwinner%20A133P-64748b?style=flat" alt="TrimUI Brick / Allwinner A133P">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/kimschultzdev/decks4all#readme"><img src="https://raw.githubusercontent.com/kimschultzdev/decks4all/HEAD/platform/icons/decks4all-1024.png" width="120" height="120" alt="Значок decks4all с двумя вертушками"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/kimschultzdev--decks4all.md">decks4all</a></strong><br>
DJ-плеер на C11/SDL2 для Linux-handheld и desktop: две деки, трёхполосные waveform, beat grid, MIDI learn и раздельный headphone cue. Пример аудиодвижка и UI для малого экрана.<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/Copyleft%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%BA%D0%BE%D0%B4-555555?style=flat" alt="Copyleft — открытый код"> <img src="https://img.shields.io/badge/R36%20Ultra%20%2F%20ROCKNIX%20%2F%20PortMaster%3B%20Windows%2C%20macOS%2C%20Linux-64748b?style=flat" alt="R36 Ultra / ROCKNIX / PortMaster; Windows, macOS, Linux">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/docs/screenshots/play.png"><img src="https://raw.githubusercontent.com/benwager/jammr/680cd83460d72fed947a81bf69d58f1b785e31fc/docs/screenshots/play.png" width="160" height="120" alt="Экран Live Play Jammr"></a></td>
<td valign="top">
<strong><a href="sources/platforms/handheld-linux/benwager--jammr.md">Jammr</a></strong><br>
Карманный инструмент для джема: синтез, 10-дорожечный overdub-лупер, управление кнопками, экспорт WAV.<br>
<img src="https://img.shields.io/badge/handheld-2563eb?style=flat" alt="Handheld Linux, Android и appliance OS"> <img src="https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D1%80%D0%B5%D1%88%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-555555?style=flat" alt="Разрешительная лицензия"> <img src="https://img.shields.io/badge/PortMaster%20%2F%20Linux%20ARM64%20%2F%20640%C3%97480-64748b?style=flat" alt="PortMaster / Linux ARM64 / 640×480">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>


### monome norns

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://monome.org/docs/norns/"><img src="https://monome.org/docs/norns/image/norns-grey.jpeg" width="160" height="107" alt="monome norns с grid-контроллером"></a></td>
<td valign="top">
<strong><a href="sources/ui/monome--norns-studies.md">norns studies</a></strong><br>
Lua application examples<br>
<img src="https://img.shields.io/badge/norns-2563eb?style=flat" alt="monome norns"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/norns-64748b?style=flat" alt="norns">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>

<table width="100%"><tr>
<td width="176" align="center" valign="middle"><a href="https://monome.org/docs/norns/reference/lib/ui"><img src="https://monome.org/docs/norns/image/norns-grey.jpeg" width="160" height="107" alt="monome norns с grid-контроллером"></a></td>
<td valign="top">
<strong><a href="sources/ui/monome--norns-ui.md">norns UI library</a></strong><br>
device-native UI toolkit<br>
<img src="https://img.shields.io/badge/norns-2563eb?style=flat" alt="monome norns"> <img src="https://img.shields.io/badge/%D0%A3%D1%81%D0%BB%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BD%D0%B5%20%D0%BA%D0%BB%D0%B0%D1%81%D1%81%D0%B8%D1%84%D0%B8%D1%86%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D1%8B-555555?style=flat" alt="Условия не классифицированы"> <img src="https://img.shields.io/badge/norns%20%2F%20Lua-64748b?style=flat" alt="norns / Lua">
<img src="assets/spacer.svg" width="2000" height="1" alt="">
</td></tr></table>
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

## Исследование: Biodata Sonification / Biofeedback

Аппаратные тракты, DSP, протоколы и проверка применимости к TrimUI Brick: [открыть исследование](docs/research/biodata-sonification/README.md).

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


