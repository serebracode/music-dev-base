# MPC Sample и Rhythmer OS

[RU](README.md) | [EN](README.en.md)

Проверено: 2026-11-19. Основной источник — [jazzyrhythmer/mpc-sample-rhythmer-os](../../../sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md), release v0.2.0, commit `c42da620d6789f605080adffb6a8096634d09bc0`.

Это отдельный профиль **MPC Sample**, не MPC One G2. Rhythmer OS — неофициальный beta custom firmware/application layer; база не подтверждает его установку или работу на физическом устройстве.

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

[Источник](../../../sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md) · [MPC One G2](../mpc-one-g2/README.md)
