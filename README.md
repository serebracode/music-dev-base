# music-dev-base

[Русский](README.md) | [English](README.en.md)

**Music software development · Hardware research · Technical references**

Техническая база по DSP, MIDI, аудиопрограммированию, интерфейсам и программируемым музыкальным устройствам.

**Владелец и maintainer:** [Denis Serebryakov (@serebracode)](https://github.com/serebracode)

[Индекс](#индекс-знаний) · [Устройства](#устройства-и-платформы) · [Софт](#софт-и-проекты-доноры) · [Исследования](#открытые-исследования) · [Источники](sources/README.md) · [Мониторинг](maintenance/README.md)

## Последнее обновление

**18 ноября 2026**

- добавлен [BrickWorld suite](sources/platforms/handheld-linux/brickworld--github.md);
- GrainBrick обновлён до [Beta 2.0](sources/platforms/handheld-linux/grainbrick--2.0-release.md);
- добавлены [матрица софта](docs/software-examples/README.md) и [карта лицензий и доноров](docs/software-examples/licensing-and-donors.md);
- уточнён аппаратный путь микрофона RG353V;
- квартальный мониторинг охватывает **86 внешних источников**.

## Индекс знаний

| Категория | Содержание |
| --- | --- |
| [Audio & DSP](sources/dsp/README.md) | synthesis, sampling, effects, audio I/O |
| [MIDI / SysEx](sources/midi-sysex/README.md) | protocols, messages, parameter exchange |
| [Audio frameworks](sources/audio-frameworks/README.md) | plug-in APIs, application frameworks, audio backends |
| [Hardware](docs/devices/README.md) | устройства, firmware, specifications и протоколы |
| [Platforms](docs/platforms/handheld-linux/README.md) | desktop, web, standalone и handheld Linux runtimes |
| [Interfaces](docs/ui/README.md) | desktop/plugin, touch, web и firmware UI |
| [Software](docs/software-examples/README.md) | приложения, implementation examples и лицензии |
| [Research](#открытые-исследования) | эксперименты и неподтверждённые вопросы |

## Устройства и платформы

| Устройство | Платформа | Документация |
| --- | --- | --- |
| [Elektron Digitone II](docs/devices/digitone-ii/README.md) | embedded instrument / Elektron firmware | manuals, MIDI/SysEx, tools, firmware research |
| [Akai MPC One G2](docs/devices/mpc-one-g2/README.md) | MPC Standalone | MPC OS, MIDI, projects, external VST2 SDK |
| [Roland SP-404MKII](docs/devices/sp-404mkii/README.md) | embedded sampler | MIDI, projects, DOOM OS, SP-ETC |
| [Anbernic RG353V](docs/platforms/handheld-linux/rg353v.md) | ARM64 Linux / Android | hardware, ALSA, microphone path, OS boundaries |
| [TrimUI Brick](docs/platforms/handheld-linux/apps-and-porting.md) | ARM64 / KNULLI | music apps, USB audio/MIDI, portability |
| [MOTU M2](docs/devices/motu-m2/README.md) | USB audio interface | audio I/O and measurement layer |
| [monome norns](docs/ui/norns-patterns.md) | Lua runtime / embedded UI | studies, scripts and interaction patterns |

## Софт и проекты-доноры

Полные каталоги: [софт по платформам](docs/software-examples/README.md) · [лицензии и пригодность доноров](docs/software-examples/licensing-and-donors.md)

| Проект | Платформа | Повторное использование |
| --- | --- | --- |
| ECHOFIELD | R36S / handheld Linux | **Permissive · MIT** — C/SDL2/ALSA donor |
| Pocket Synth | R36S / macOS | **Permissive · MIT** — C++/SDL2 donor |
| iPlug2 | desktop, mobile, web | **Permissive** — zlib-like terms; проверить bundled libraries |
| VSTGUI | desktop plug-ins | **Permissive** — BSD-style terms |
| LVGL / Dear ImGui / Nuklear | embedded и engineering UI | **Permissive** — MIT либо допустимая альтернативная лицензия |
| audio/ui | Web Audio | **Permissive · MIT** — accessible controls |
| BrickWorld suite | TrimUI Brick / KNULLI | **Copyleft · GPL-3.0** |
| TrackWerk | KNULLI / Android | **Copyleft · GPL-3.0-or-later** |
| JUCE modules | desktop, mobile, plug-ins | **Conditional** — AGPLv3 либо commercial licence; examples — ISC |
| GrainBrick | TrimUI Brick, RG40XXV / KNULLI | **Reference only** — собственный код закрыт |

Доступность исходников не означает автоматического разрешения на перенос. Проверяются точный LICENSE на pinned commit, file headers, dependencies, fonts, samples и assets.

## Открытые исследования

| ID | Предмет | Evidence | Progress | Следующее действие |
| --- | --- | --- | --- | --- |
| `MIC-RG353V-001` | встроенный микрофон RG353V | source-backed hardware path + external author report | Needs validation | [WAV/quality test и reboot persistence](docs/platforms/handheld-linux/mic-validation.md) |
| `MPC-G2-VST` | внешние VST2 на MPC One G2 | documented SDK; G2 result отсутствует | Open | [сборка, scan и load test на G2](docs/devices/mpc-one-g2/plugin-development.md) |
| `SOURCE-LICENSES` | перенос кода и assets | проверяется отдельно для каждого источника | Ongoing | сверять LICENSE/NOTICE и зависимости до импорта |

**Evidence:** Documented · External report · Locally verified · Device verified · Hypothesis  
**Progress:** Open · Needs validation · Confirmed · Rejected · Closed · Ongoing

<details>
<summary><strong>Как пользоваться базой</strong></summary>

1. Откройте категорию в [индексе](#индекс-знаний).
2. Перейдите к профилю устройства или платформы.
3. Проверьте Evidence, версию firmware/OS и карточки первоисточников.
4. Не переносите вывод на соседнюю модель без отдельного теста.

Правила для агентов: [AGENTS.md](AGENTS.md).

</details>

<details>
<summary><strong>Добавление источников</strong></summary>

- один URL — одна карточка;
- фиксируются дата, способ проверки, версия и лицензия;
- новая карточка добавляется в индекс раздела и квартальный мониторинг.

[Инструкция](CONTRIBUTING.md) · [Шаблон карточки](templates/source.md)

</details>

<details>
<summary><strong>Исследование и валидация</strong></summary>

Степень доказательности и прогресс задачи фиксируются отдельно. Hardware-результат требует модель, OS/firmware, процедуру, логи или артефакты и наблюдаемый результат.

Открытые вопросы не повышаются до фактов без воспроизводимой проверки.

</details>

<details>
<summary><strong>Автоматический мониторинг</strong></summary>

Софт и документация проверяются **ежеквартально — 17 февраля, мая, августа и ноября**. Отслеживаются repositories, releases/tags, LICENSE, README, CHANGELOG, manuals, firmware/download pages и сайты проектов.

Мониторинг сообщает об изменениях, но не устанавливает софт и не обновляет знания автоматически.

[Описание мониторинга](maintenance/README.md)

</details>
