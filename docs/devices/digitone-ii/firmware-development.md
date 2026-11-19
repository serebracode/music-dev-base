# Разработка и исследование firmware Digitone II

Проверено: 2026-11-19. Основной источник — [angellinares/dn2_firmware_explore](../../../sources/devices/elektron/angellinares--dn2-firmware-explore.md), commit `0394bbd627e40c8beb6a39e2ff368dad81d9afc0`.

Это не официальная документация Elektron и не готовая «альтернативная ОС». Проект даёт воспроизводимый toolchain для анализа, guarded modifications, rebuild и проверки пользовательской копии firmware. Исходные или изменённые файлы Elektron в репозитории не хранятся.

## Область применения

- Инструменты читают firmware Digitone II, оригинального Digitone и Digitone Keys.
- Текущий набор модов предназначен прежде всего для **Digitone II OS 1.11**.
- Некоторые ветки и порты затрагивают 1.12, но совместимость нельзя переносить между версиями без отдельной проверки.
- Browser tools и CLI должны создавать одинаковый файл byte-for-byte; это проверяется тестом.

## Firmware pipeline

```text
Elektron .syx
  → SysEx transport (8-in-7 packets)
  → decoded byte stream
  → ELE3 container
  → sections, raw or aPLib-compressed
  → MAIN OS: big-endian ColdFire V4e
  → section 7: SHARC+ DSP boot stream
```

Для DN2 контейнер защищён HMAC-SHA256. Проект пересчитывает checksum, offsets и signature при rebuild. Для DN1 trailer состоит из нулей и подписи нет.

MAIN OS загружается по адресу `0x40000400`. C++ RTTI names остаются в image и используются для symbol/disassembly research. SHARC-часть исследуется отдельно от control processor.

## Toolchain `dnfw`

Python 3.11+, runtime dependencies отсутствуют. Опциональный Rust packer ускоряет сборку; Python и Rust должны давать одинаковые bytes.

| Команда | Назначение |
| --- | --- |
| `dnfw inspect` | transport, container, sections и integrity fields |
| `dnfw extract` | извлечение и распаковка sections |
| `dnfw build` | rebuild с заменой section и пересчётом integrity |
| `dnfw diff` | section-by-section comparison |
| `dnfw check --stock` | safety checklist modified image против stock |
| `dnfw mods list/apply/extract` | declared mods |
| `dnfw mods matrix` | все пары модов в обоих порядках |
| `dnfw patch list/apply` | same-length guarded patches |
| `dnfw params`, `symbols`, `symbolmap` | parameter table и symbol research |
| `dnfw disasm`, `validate-disasm`, `cave`, `fn` | ColdFire analysis и code caves |
| `dnfw ldr` | SHARC boot-stream walk |
| `dnfw waverider` | wavetable scan, reduce, bake и reference render |

Перед записью результата build/patch/mod загружает полученный image заново и проверяет его. Патчи содержат expected-byte guards и отказываются работать с неподходящим baseline.

## Моды DN2 1.11

### Синтез, modulation и MIDI

- `lfo4`: четвёртый polyphonic LFO, состояние хранится в project.
- `arpmodes`: SHUF и RAND.
- `fxmod`: LFO destinations для 24 Chorus/Delay/Reverb parameters.
- `moddest`: ещё 13 per-voice destinations.
- `lfowaves`: семь LFO shapes, включая пользовательские wavetables.
- `midiarp`: arpeggiator на MIDI tracks.
- `layermidi`: TRACK WILL TRIGGER отправляет notes/chords/releases на MIDI track.
- `arpplocks`: MODE, SPEED, RANGE и N.LEN как per-trig locks.
- `transients`: пользовательские samples вместо FM drum transient bank.
- `sendloop`: более короткий DSP frame-send loop.
- `lfolength`: исправление ONE/HALF для audio и MIDI tracks.
- `waverider`: alpha/beta sixth machine с двумя wavetable oscillators, sub, noise, FM, folding, warping и formant processing.

### Workflow и поведение

- `bootscreen`, `reloadconfirm`, `arpscale`, `directjump`, `degreetranspose`, `songguard`.
- MODS page показывает установленные mods и versions.
- Mod Composer использует сгенерированную compatibility matrix и блокирует несовместимые сочетания.

Не все статусы равны. Большинство основных модов помечены upstream как hardware-confirmed; `directjump` и `degreetranspose` опираются на external reports; отдельные изменения `arpplocks` emulator-checked; Waverider остаётся alpha/beta, хотя его ранний build проверялся на устройстве.

## Compatibility model

`dnfw mods matrix` прогоняет каждую пару в обоих порядках:

- **yes** — disjoint changes, оба порядка принимаются;
- **order** — разрешён только один порядок; другой должен быть отклонён guard;
- **no** — overlap или semantic conflict.

Матрица генерируется из кода и не должна редактироваться вручную. Несколько комбинаций проходили hardware test, но это не доказывает любую комбинацию из matrix.

## Проверка изменений

Проект разделяет evidence:

1. parse/build integrity и повторная загрузка результата;
2. boot from reset в digikit emulator;
3. audio engine и save/load;
4. ColdFire encoding checks;
5. отдельные emulator harnesses для mods;
6. SHARC runner против Python reference;
7. frame-word census и stock controls;
8. заранее написанный hardware test plan;
9. только владелец выполняет flashing и device tests.

Эмулятор не моделирует полноценное storage: eMMC/SD path ограничен, поэтому +Drive data нельзя считать device-verified по emulator result.

## +Drive

Исследование описывает Kingston eMMC, которую firmware видит как примерно 23.05 GiB, без filesystem: projects, presets, kits и working state лежат в fixed slots. По анализу upstream около 2.1 GiB используется stock layout, остальное рассматривается как потенциальное пространство для sample/wavetable library.

Это исследовательская гипотеза с evidence grades, а не разрешение писать в свободные sectors. До hardware validation любые записи в +Drive запрещены; сначала полный DNX backup.

## Browser tools и UI

[Сайт проекта](../../../sources/devices/elektron/angellinares--dn2-firmware-explore-site.md) содержит static browser tools; файлы обрабатываются локально и не загружаются на сервер:

- Mod Composer;
- Firmware Check;
- LFO Shape Bench;
- Glyph Editor;
- Glyph Animator;
- отдельные mod pages.

Это хороший UI-reference для firmware tooling: browser и CLI имеют один build model, output versioned, incompatible combinations disabled, а flashing остаётся отдельным ручным действием.

## Связанный emulator reference

[digiemu](emulation.md) даёт полноценный firmware emulator и headless checker для Digitakt/Digitone mk1 и Model:Cycles/Samples. Он полезен как методология CI, timing и evidence labels, но не является подтверждённым DN2 target; его mk1 symbols, addresses и results нельзя переносить на Digitone II.

## Recovery-first flashing

1. Сделать полный +Drive backup через DNX.
2. Сначала доказать возврат на stock через Early Start-up Menu.
3. Для recovery использовать MIDI DIN: upstream указывает, что USB MIDI bootloader route не работает.
4. Хранить оригинальный stock OS и checksum отдельно.
5. Проверить modified image через `dnfw check --stock` и emulator gates.
6. Тестировать один mod на новом/копированном project.
7. Записать OS version, mods, order, checksum и фактический device result.

Агент не прошивает устройство. Это отдельно закреплено в upstream `AGENTS.md`.

## Связанный OS 1.12 проект

[Overtone 1.6](overtone.md) использует dnfw container/build/signing, но является отдельной custom firmware для OS 1.12. Его machines, per-track inserts, GROOVE и modulation system нельзя считать совместимыми с OS 1.11 mods без port audit.

## Лицензия

Код проекта — AGPL-3.0-or-later. Это copyleft/reference source, не permissive donor для закрытого продукта. MIT/GPL third-party components перечислены в `THIRD-PARTY.md`; при переносе кода нужны совместимость лицензий, notices и публикация source по условиям AGPL.

[Repository source card](../../../sources/devices/elektron/angellinares--dn2-firmware-explore.md) · [Website card](../../../sources/devices/elektron/angellinares--dn2-firmware-explore-site.md) · [Agent workflow](../../../sources/agent-skills/dn2-firmware-explore--agent-workflow.md)
