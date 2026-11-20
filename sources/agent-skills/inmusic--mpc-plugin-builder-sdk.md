# MPC Plugin Builder SDK — agent skills

- **Repository:** https://github.com/inmusic-software/mpc-plugin-builder-sdk
- **Проверенный commit:** `a5949cf6fe2cbfb95bcbe0ddf1f7ef555e71f2be`.
- **Primary instructions:** [AGENTS.md](https://github.com/inmusic-software/mpc-plugin-builder-sdk/blob/a5949cf6fe2cbfb95bcbe0ddf1f7ef555e71f2be/AGENTS.md)
- **Лицензия:** MIT.
- **Проверено:** 2026-11-19; README, LICENSE, AGENTS.md и объявленный skill set.

## Навыки

| Skill | Назначение |
| --- | --- |
| `mpc-plugin-new` | scaffold → DSP/UI → build/test нового инструмента или эффекта |
| `mpc-plugin-dsp` | realtime audio, параметры, MIDI и state |
| `mpc-plugin-ui` | JSON UI, pages, Q-Links, skins |
| `mpc-plugin-build` | native, arm32 и arm64 builds; validation |
| `mpc-plugin-test` | host simulator, отчёты и WAV renders |
| `mpc-plugin-package` | distributable zip и install instructions |
| `mpc-plugin-deploy` | network install/list/update/remove/export через официальный tool |
| `mpc-plugin-presets` | built-in programs |
| `mpc-plugin-troubleshoot` | SDK/device problems |

## Как использовать в нашей базе

Это project-specific skills: применять внутри checkout соответствующей версии SDK, после чтения текущих `AGENTS.md`, docs и исходников. Они не отменяют разрешения пользователя, правила репозитория или аппаратную проверку.

Критические ограничения upstream: не аллоцировать, не блокировать и не выполнять I/O в audio `process()`; сохранять plugin/parameter identity; не копировать proprietary firmware/VST SDK; устанавливать или перезапускать MPC только по явному разрешению пользователя. Завершённость plug-in требует успешных build и host-simulator tests.

MPC One G2 не назван среди подтверждённых targets в текущем README: его поддержка остаётся отдельной аппаратной гипотезой.

[Карточка SDK](../devices/akai/inmusic-software--mpc-plugin-builder-sdk.md) · [Каталог навыков](../../docs/agent-skills/README.md)
