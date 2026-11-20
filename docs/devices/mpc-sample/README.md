# MPC Sample: альтернативный софт и исследования

[RU](README.md) | [EN](README.en.md)

Обновлено: 2026-11-20. Это отдельный профиль **MPC Sample**, не MPC One G2. Ни один результат нельзя переносить на соседнюю модель без отдельной проверки firmware, architecture и hardware.

## Карта проектов

| Проект | Роль | Лицензия / reuse | Главное для исследования |
| --- | --- | --- | --- |
| [Rhythmer OS](../../../sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md) | groovebox/application layer | mixed/copyleft | generative engines, sound visualization, source locks |
| [Melodee](../../../sources/devices/akai/keremimo--melodee-sample.md) | 16-track groovebox и plug-in host | AGPL-3.0-only / B | sequencing, sampling, song/looper, UI, VST3/LV2/CLAP/Open MPC/VST2 hosting |
| [SampQOL OS](../../../sources/devices/akai/snarebes--sampqol-os.md) | SD-card QOL mod | closed custom licence / D | stock-workflow extension, mixer, chopping, project safety, control mapping |
| [MiniMod](../../../sources/devices/akai/ioma8--mpc-minimod.md) | Rust mod и converter research | MIT / A | sample/DSP workflow, tests, hypotheses, device probes и project formats |

Все проекты неофициальные и требуют точного совпадения целевой firmware. База не подтверждает их установку или работу на физическом устройстве.

## Rhythmer OS

## Что содержит проект

- 16-track project/pattern model;
- sampler, sequencer, mixer, effects и project format из Melodee/sample-base;
- 22 instrument entries, 36 complete Rhythmer Kits и 2 888 sound selections по заявлению v0.2.0;
- VST2/VST3 hosting и armv7 bridge из upstream;
- GEN8, Acid и Break generation/workflows;
- native 320×240 monochrome UI;
- source/release locks, checksums, tests и component-level attribution.

GEN8 и Break работают с native patterns вне audio callback. Проект различает original upstream material, local adaptations и исключённые external banks/recordings.

## Статус проверки

Upstream software verification охватывает audio tests, plug-in loading/state, navigation, UI previews, text fit, patterns, kits и source hashes. Это не подтверждает physical display contrast, controls, latency, USB, storage, install/recovery или acoustic output. Автор прямо оставляет эти пункты owner beta testing.

## Визуализация звучания

[Отдельная исследовательская карта](../../research/sound-visualization.md) разбирает самое ценное решение проекта: engine-specific geometric sculptures вместо ложного spectrum/waveform display.

Скульптуры реагируют на track meter, note state, pitch, pan, preset и selected pad. Это state-driven и semantic visualization, а не измерение аудиосигнала. Sound QA выполняется отдельно через фиксированные render conditions и peak/RMS/DC/clipping checks.

## Лицензии

Корень заявляет AGPL-3.0, но состав проекта смешанный: AGPL/GPL components, MIT wrappers/DSP, OFL fonts и отдельные asset/trademark conditions. Класс reuse — copyleft/conditional; это не единый permissive donor.

## Безопасность

База не хранит release ZIP, firmware image, copyrighted sound banks или device dumps. До любой установки нужны official recovery procedure, backup, exact hardware/OS identification и отдельная задача владельца.

[Источники Akai](../../../sources/devices/akai/README.md) · [Примеры ПО](../../software-examples/README.md) · [MPC One G2](../mpc-one-g2/README.md)
