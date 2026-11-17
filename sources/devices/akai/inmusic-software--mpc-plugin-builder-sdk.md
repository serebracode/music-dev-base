# inmusic-software/mpc-plugin-builder-sdk

- **URL:** https://github.com/inmusic-software/mpc-plugin-builder-sdk
- **Автор / организация:** inmusic-software (GitHub Organization)
- **Тип:** открытый MPC Plugin SDK; MIT по README.
- **Раздел и теги:** devices/akai; MPC, VST2 ABI, C++, DSP, ARM cross-compilation, UI, packaging.
- **Задача:** создавать instrument/effect plugins для MPC standalone.
- **Статус знаний:** первичный источник от организации inMusic по признаку владельца GitHub-репозитория; всё равно сверять release/лицензию перед применением.
- **Дата и способ проверки:** 2026-11-17; прочитаны README.md (`c74c12db62f40afba69bb4cfb0b368893ef9635d`), GETTING_STARTED.md (`3290e14a0cd308774c90a595ab2360ef79454204`) и docs/overview.md (`911cbdafaafdee4ac649d863f877aefcc42107eb`).
- **Версия / условия:** MPC OS >= 3.10.1; включить Preferences → Enhancements (Beta) → Enable Enhancements и External Plugin Support.
- **Совместимость:** SDK явно перечисляет MPC One и One+ в ARM32 group, но не называет MPC One G2. G2 — hardware verification required.
- **Лицензия:** MIT, без кода Steinberg VST SDK по README; проверять LICENSE и лицензии переносимого DSP-кода.
- **Риск:** plugin загружается внутри процесса MPC; баг может freeze/restart устройство, сторонние плагины не поддерживаются inMusic.

## Полезное

SDK даёт C++ framework, DSP blocks, ARM32/ARM64 build, host simulator, JSON UI/Q-Links, validator и packager. Пакет устанавливается как каталог в `VST2 Plugins` на SD/USB.

## Связь

- [Разработка плагинов для MPC](../../../docs/devices/mpc-one-g2/plugin-development.md)
- [Практический маршрут SDK](../../../docs/devices/mpc-one-g2/plugin-builder-sdk.md)
- [индекс Akai](README.md)
