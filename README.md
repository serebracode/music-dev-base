# music-dev-base

[Русский](README.md) · [English](README.en.md)  
**Владелец и maintainer:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

Техническая база по DSP, MIDI, плагинам, интерфейсам и программируемым музыкальным устройствам.

[Знания](#карта-знаний) · [Устройства](#устройства-и-среды) · [Доноры](#открытые-компоненты-и-доноры) · [Исследования](#очередь-исследований) · [Источники](sources/README.md) · [Мониторинг](maintenance/README.md)

> [!NOTE]
> **Обновлено 19 ноября 2026.** Добавлена [карта экранных параметров Digitone II](docs/devices/digitone-ii/display-grammar.md): stock/custom границы и план атласа DN2-DISPLAY-001. Дополнительно скачана официальная OS 1.12, проверены SHA-256 и иллюстрации AMP/FX руководства; успешно запущена stock 1.12 в ElekLabs/digikit и просмотрены [18 кадров шести параметров](docs/devices/digitone-ii/display-atlas-1.12.md). Добавлен Rhythmer OS для MPC Sample и исследование sound visualization: signal, descriptors, performance state и semantic geometry. Квартально отслеживаются **143 внешних источника**.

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
| [Akai MPC Sample / Rhythmer OS](docs/devices/mpc-sample/README.md) | open beta groovebox layer, engines, GEN/Break и визуализация звучания |
| [Akai MPC One G2](docs/devices/mpc-one-g2/README.md) | MPC OS, MIDI, projects, external VST2 SDK |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.md) | MIDI, projects, DOOM OS, SP-ETC |
| [Anbernic RG353V](docs/platforms/handheld-linux/rg353v.md) | Linux/Android, ALSA, microphone path |
| [TrimUI Brick / Brick Pro](docs/platforms/handheld-linux/trimui-brick-development.md) | SDK, audio/MIDI architecture, apps, известные отказы и test plan |
| [MOTU M2](docs/devices/motu-m2/README.md) | USB audio и measurement layer |
| [monome norns](docs/ui/norns-patterns.md) | Lua, scripts, UI patterns |

## Открытые компоненты и доноры

[Полная лицензионная карта](docs/software-examples/licensing-and-donors.md)

| Reuse | Проекты | Условия |
| --- | --- | --- |
| **Permissive** | Handkit, ECHOFIELD, Pocket Synth, iPlug2, VSTGUI, LVGL, Dear ImGui, Nuklear, audio/ui, SAF core, vcv-panel-gen | основной пул доноров; сохранить notices и проверить dependencies |
| **Copyleft** | BrickWorld, TrackWerk, SP4T, dn2_firmware_explore, digiemu, Rhythmer OS | только GPL-compatible продукты |
| **Conditional** | PolyBrik, JUCE modules, VCV Rack code, AriaModules | mixed/component-specific terms; сверить лицензионную карту |
| **Reference only** | GrainBrick, EUCLIDTRACK, M8Tape, brickio/TrimUI Resources, VCV graphics, Faceplate | закрытый код или неподтверждённая лицензия; реализацию не копировать |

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
