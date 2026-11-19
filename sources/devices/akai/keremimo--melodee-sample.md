# keremimo/melodee-sample

- **URL:** https://github.com/keremimo/melodee-sample
- **Проверенный commit:** `f11466589c7d28a3dd386c15a30743a6abc23fa3` (2026-11-18).
- **Тип:** 16-track groovebox/application layer для Akai MPC Sample.
- **Цель:** firmware 1.3.0.12; запускается с microSD вместо stock application, не записывает firmware.
- **Лицензия:** AGPL-3.0-only для Melodee; JUCE используется по AGPLv3; fonts — SIL OFL 1.1; logo/backdrop boot animation не покрыты AGPL.
- **Reuse:** **B — copyleft** для кода. Assets, fonts, plug-ins и submodule `sample-base` проверять отдельно.
- **Проверено:** 2026-11-19; README, LICENSE и дерево документации. Код и устройство не запускались.

## Что содержит

Melodee объединяет 16 tracks, patterns/sequences/song, kits и keygroups, sampling/chop/stems, audio/MIDI tracks, looper, mixer и plug-in chains. Заявлен host для VST3, LV2, CLAP, Open MPC и VST2 на ARM Linux, включая 32-bit bridge, latency compensation, presets и project state.

Особенно полезны `docs/GUIDE.md`, `docs/MELODEE.md`, design notes для looper/MIDI tracks, page previews, тесты, release checks и разделение app/runtime через submodule `sample-base`. Это глубокий reference по groovebox workflow, малому экрану, hardware controls и plug-in hosting.

## Границы и безопасность

- Это **MPC Sample**, а не MPC One G2; совместимость между устройствами не переносить.
- Перед установкой требуется backup карты. Автор предупреждает о beta-состоянии и привязке к точной firmware.
- Не архивировать release binaries или чужие assets без отдельной проверки прав.
- Заимствование кода требует AGPL-compatible продукта и полного dependency/asset audit.

## Связи

- [Индекс Akai](README.md)
- [Примеры музыкального ПО](../../../docs/software-examples/README.md)
- [Лицензии и доноры](../../../docs/software-examples/licensing-and-donors.md)
