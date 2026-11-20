# Лицензии и пригодность софта как донора

Проверено: 20 ноября 2026. Это инженерная классификация, а не юридическая консультация. Перед фактическим переносом кода всегда проверяются LICENSE конкретного commit/tag, заголовок каждого файла, зависимости, fonts, samples и assets.

## Приоритеты

| Класс | Что означает |
| --- | --- |
| A — permissive donor | Код обычно можно встраивать и изменять в open-source или proprietary проекте при сохранении требуемых notices |
| B — copyleft donor | Код можно изучать и переносить только в совместимый copyleft-проект с выполнением требований о source distribution |
| C — conditional / mixed | Разные части имеют разные лицензии либо требуется выбор open/commercial режима |
| D — reference only | Закрытый код или лицензия не подтверждена; можно изучать идеи и поведение, но не копировать реализацию |

## Кандидаты

| Проект | Подтверждённая лицензия | Класс | Что полезно как донор | Основное обязательство / риск |
| --- | --- | --- | --- | --- |
| MPC Plugin Builder SDK | MIT at commit a5949cf6fe2c | A | official C++ framework, DSP blocks, host simulator, UI schemas, tools, examples and agent skills | сохранить MIT notice; проверить заимствованный DSP/content/assets; MPC One G2 пока не подтверждён |
| MiniMod | MIT at commit 0a29d662de80 | A | Rust device-mod patterns, tests, hypotheses, project converter и format/device probes | отдельно проверить WAV/project fixtures, dependencies и SDK |
| Melodee | AGPL-3.0-only at commit f11466589c7d | B | groovebox architecture, plug-in hosting, UI, sequencing, sampling и tests | derivatives/network use должны выполнять AGPL; fonts, boot graphics, plug-ins и submodule имеют отдельные условия |
| SampQOL OS | custom freeware, all rights reserved | D | behaviour, hardware-control mapping, recovery и project-safety reference | запрещены redistribution и mirrors; без разрешения допустимы только использование и частное изучение/изменение |
| ECHOFIELD | MIT | A | C/SDL2/ALSA granulator, diagnostics, handheld deployment | сохранить copyright и MIT notice; отдельно соблюдать licenses fonts |
| Pocket Synth | MIT по metadata репозитория | A | C++/SDL2 synth и small-screen controls | перед копированием сверить точный LICENSE и file headers на pinned commit |
| LVGL | MIT | A | embedded widgets, rendering, input abstraction | сохранить MIT notice; проверить licenses bundled examples/assets |
| Dear ImGui | MIT | A | immediate-mode engineering UI и diagnostics | сохранить MIT notice |
| Nuklear | MIT или Public Domain на выбор | A | single-header immediate-mode UI для constrained C projects | для предсказуемого compliance использовать MIT path и сохранить notice |
| audio/ui (Ouest Labs) | MIT | A | accessible web audio controls | сохранить MIT notice; проверить package dependencies |
| AudioKit Controls | MIT | A | SwiftUI knobs, sliders, pads | сохранить MIT notice; проверить совместимость Swift/package versions |
| iPlug2 | permissive zlib-like license; WebView part MIT | A | cross-platform plug-in/app framework и examples | не искажать origin, отметить изменённые sources, сохранить notice; проверить third-party libraries |
| VSTGUI | BSD-style 3-clause terms | A | plug-in GUI toolkit | сохранить notices, disclaimer и не использовать имя Steinberg для endorsement |
| BrickWorld suite | GPL-3.0 | B | Python/Pygame UI, native C/ALSA engines, USB drift correction, MIDI и project state | производная работа и distribution должны быть GPL-compatible; предоставить соответствующий source и notices |
| 404tui | GPL-3.0-or-later | B | Go USB/project stack, simulator, generators, terminal/web/handheld UI и replay | GPL-compatible reuse; audit SparkyMK2, Go dependencies и assets |
| TrackWerk | GPL-3.0-or-later по README | B | multitrack workflow и handheld/Android architecture | перед переносом проверить LICENSE; derivative distribution должна выполнять GPL |
| JUCE examples | ISC | A для examples | отдельные учебные examples | не переносить это разрешение на JUCE modules |
| JUCE modules | AGPLv3 или commercial JUCE licence | C | full desktop/mobile/plugin framework | AGPL подходит только совместимому open-source сценарию; иначе нужна commercial licence |
| Handkit | MIT на commit 75d0e6825005f86356afb581b178b69d17173098 | A | SDL3 handheld SDK, reproducible toolchain, controls и packaging | проверить licenses Conan/SDL/toolchain dependencies и target support |
| TortOS Installer | GPL-3.0-or-later; версии до 2.0.0 были MIT | B | installer/update workflow и SD-card safety | не переносить лицензию installer на саму OS и её Buildroot packages |
| PolyBrik | mixed: Tracker CE terms, proprietary synth/DSP archives, Apache presets, sample/dependency licences | C | platform layer, UI adaptation и patch isolation | whole-product clone restrictions; выбирать только конкретные компоненты после per-file audit |
| EUCLIDTRACK | root LICENSE не найден | D | button-first synth UI, scenes/macros/modulation patterns | код и assets не копировать до явной лицензии |
| M8Tape | root LICENSE не найден | D | multichannel-capture architecture и test cases | использовать как design reference; device capture ещё не подтверждён |
| TrimUI Brick Resources / brickio | root LICENSE не найден | D | audio/MIDI enumeration, performance logging, hardware integration | перспективный reference, но не donor до выяснения прав |
| trimui-fixes | root LICENSE не найден | D | маленький воспроизводимый USB routing workaround | идея/diagnostics допустимы; код не копировать без разрешения |
| GrainBrick application | собственный код закрыт | D | продуктовые идеи, interaction и test cases | реализацию не копировать; bundled third-party source не открывает собственный код GrainBrick |

## Решение для агента

1. Сначала искать класс A и проверять точный файл LICENSE на pinned commit.
2. Если подходящий код только класса B, остановиться и проверить, совместима ли лицензия всего будущего продукта.
3. Для класса C отделить permissive examples от framework modules и commercial terms.
4. Для класса D использовать только публичные спецификации, наблюдаемое поведение и собственную независимую реализацию.
5. Никогда не считать screenshots, manuals, samples, fonts или presets автоматически покрытыми лицензией исходного кода.

## Что отслеживать

Квартальный мониторинг должен обнаруживать изменение repository commit, release/tag, LICENSE и ключевых README/CHANGELOG. После сигнала класс донора пересматривается вручную: автоматический монитор не принимает лицензионных решений.


## Модульные UI, spatial audio и agent skills

| Проект | Класс | Практическое решение |
| --- | --- | --- |
| Spatial Audio Framework core / SOFA reader | Permissive (ISC) | сильный DSP-донор; optional GPL modules и performance libraries проверять отдельно |
| vcv-panel-gen / Eurorack Panel Designer | Permissive (MIT) | доноры tooling и spec-driven layout; bundled assets/fonts проверять отдельно |
| audio/ui skills | Permissive (MIT) | инструкции можно изучать и адаптировать, но API/commands перепроверять по версии |
| SP4T | Copyleft (GPL-3.0-only) | алгоритмы и архитектура полезны как reference; code reuse только в GPL-compatible продукте |
| VCV Rack code | Conditional | GPLv3-or-later с Non-Commercial Plugin License Exception и отдельной commercial policy |
| VCV Component Library graphics | Reference / non-commercial | CC BY-NC 4.0; не включать в коммерческий продукт без отдельного разрешения |
| AriaModules | Mixed | code GPL-3.0, graphics/fonts имеют отдельные CC/OFL/custom terms |
| Faceplate | Reference only | primary repository недоступен, marketplace terms противоречивы; reuse запрещён до нового audit |


## Digitone firmware research

| Проект | Лицензия | Класс | Решение |
| --- | --- | --- | --- |
| dn2_firmware_explore / dnfw | AGPL-3.0-or-later | B — copyleft | сильный reference/toolchain donor для open AGPL-compatible проекта; не переносить код в закрытый продукт |

Полезные переносимые на уровне подхода идеи: expected-byte guards, generated mod matrix, CLI/browser byte parity, layered emulator/hardware evidence и recovery-first workflow. Firmware Elektron и patched images не архивируются.


## Overtone и Digitone modding skill

| Проект | Лицензия | Класс | Решение |
| --- | --- | --- | --- |
| Overtone 1.6 | AGPL-3.0-or-later | B — copyleft | использовать как reference или в AGPL-compatible продукте; firmware/artifacts Elektron не копировать |
| digitone-2-modding-skill | MIT core + GPL-2.0 derived files | C — mixed | instructions/tools проверять per-file; GPL-derived emulator material не считать MIT |


## Эмуляция Elektron

| Проект | Лицензия | Класс | Решение |
| --- | --- | --- | --- |
| digiemu | GPL-2.0-or-later; vendored Unicorn/QEMU patches требуют отдельного учёта | B — copyleft | сильный reference для firmware CI, ColdFire/SHARC, timing и evidence model; код только для GPL-compatible продукта, firmware Elektron не копировать |


## MPC Sample

| Проект | Лицензия | Класс | Решение |
| --- | --- | --- | --- |
| Rhythmer OS 0.2.0 | root AGPL-3.0; AGPL/GPL/MIT/OFL и asset-specific terms внутри | C — mixed/copyleft | сильный architecture/UI/research reference; переносить только выбранный компонент после SPDX, source-pin, dependency и asset audit; closed product несовместим с AGPL/GPL кодом |
