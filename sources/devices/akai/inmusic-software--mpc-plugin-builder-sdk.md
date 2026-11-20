# inmusic-software/mpc-plugin-builder-sdk

- **URL:** https://github.com/inmusic-software/mpc-plugin-builder-sdk
- **Автор / организация:** inmusic-software (GitHub Organization)
- **Тип:** открытый MPC Plugin SDK; MIT по README.
- **Раздел и теги:** devices/akai; MPC, VST2 ABI, C++, DSP, ARM cross-compilation, UI, packaging.
- **Задача:** создавать instrument/effect plugins для MPC standalone.
- **Статус знаний:** первичный источник от организации inMusic по признаку владельца GitHub-репозитория; всё равно сверять release/лицензию перед применением.
- **Дата и способ проверки:** 2026-11-19; README, LICENSE и AGENTS.md на commit `a5949cf6fe2cbfb95bcbe0ddf1f7ef555e71f2be`.
- **Версия / условия:** MPC OS >= 3.10.1; включить Preferences → Enhancements (Beta) → Enable Enhancements и External Plugin Support.
- **Совместимость:** SDK явно перечисляет MPC One и One+ в ARM32 group, но не называет MPC One G2. G2 — hardware verification required.
- **Лицензия:** MIT; LICENSE подтверждён. SDK не содержит Steinberg VST SDK. Отдельно проверять лицензии переносимого DSP-кода, content и assets.
- **Риск:** plugin загружается внутри процесса MPC; баг может freeze/restart устройство, сторонние плагины не поддерживаются inMusic.

## Полезное

SDK даёт C++ framework, DSP blocks, ARM32/ARM64 build, host simulator, JSON UI/Q-Links, validator и packager. Пакет устанавливается как каталог в `VST2 Plugins` на SD/USB.

`AGENTS.md` и одинаковые наборы `.agents/skills/` / `.claude/skills/` описывают девять workflow: new, DSP, UI, build, test, package, deploy, presets и troubleshoot. Их следует применять только с соответствующей версией SDK и текущей документацией; build и host-simulator test обязательны, а установка на устройство требует отдельного разрешения пользователя.

## Связь

- [Разработка плагинов для MPC](../../../docs/devices/mpc-one-g2/plugin-development.md)
- [Практический маршрут SDK](../../../docs/devices/mpc-one-g2/plugin-builder-sdk.md)
- [Навыки AI-агентов SDK](../../agent-skills/inmusic--mpc-plugin-builder-sdk.md)
- [индекс Akai](README.md)
