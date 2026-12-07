---
id: "source-devices-akai-inmusic-software-mpc-plugin-builder-sdk"
title: "inmusic-software/mpc-plugin-builder-sdk"
url: "https://github.com/inmusic-software/mpc-plugin-builder-sdk"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "MPC OS >= 3.10.1; включить Preferences → Enhancements (Beta) → Enable Enhancements и External Plugin Support."
commit: "a5949cf6fe2cbfb95bcbe0ddf1f7ef555e71f2be"
license: "MIT"
license_status: "verified"
license_notes: "MIT; LICENSE подтверждён. SDK не содержит Steinberg VST SDK. Отдельно проверять лицензии переносимого DSP-кода, content и assets."
reuse: "A"
devices: ["mpc-one-g2"]
topics: ["devices","akai","mpc","vst2-abi","c","dsp","arm-cross-compilation","ui","packaging"]
monitor: [{"id":"github:inmusic-software/mpc-plugin-builder-sdk","name":"GitHub: inmusic-software/mpc-plugin-builder-sdk","kind":"github","repo":"inmusic-software/mpc-plugin-builder-sdk","files":["README.md","CHANGELOG.md","LICENSE","AGENTS.md","docs/changelog.md",".agents/skills/mpc-plugin-new/SKILL.md",".agents/skills/mpc-plugin-dsp/SKILL.md",".agents/skills/mpc-plugin-ui/SKILL.md",".agents/skills/mpc-plugin-build/SKILL.md",".agents/skills/mpc-plugin-test/SKILL.md",".agents/skills/mpc-plugin-package/SKILL.md",".agents/skills/mpc-plugin-deploy/SKILL.md",".agents/skills/mpc-plugin-presets/SKILL.md",".agents/skills/mpc-plugin-troubleshoot/SKILL.md"],"order":21}]
software: [{"group":"akai","order":54,"name":"MPC Plugin Builder SDK","role_ru":"instrument/effect SDK, host simulator и agent skills","role_en":"instrument/effect SDK, host simulator and agent skills","platform_ru":"MPC OS, ARM, desktop host","platform_en":"MPC OS, ARM, desktop host","reuse":"A","preview":{"status":"verified-external","source_url":"https://github.com/inmusic-software/mpc-plugin-builder-sdk#readme","image_url":"https://raw.githubusercontent.com/inmusic-software/mpc-plugin-builder-sdk/HEAD/ui-kit/preview.png","width":940,"height":600,"alt_ru":"Интерфейс plug-in из MPC Plugin Builder SDK","alt_en":"Plug-in interface from the MPC Plugin Builder SDK","rights":"External source preview only; not stored in this repository."}}]
---
# inmusic-software/mpc-plugin-builder-sdk

## Полезное

SDK даёт C++ framework, DSP blocks, ARM32/ARM64 build, host simulator, JSON UI/Q-Links, validator и packager. Пакет устанавливается как каталог в `VST2 Plugins` на SD/USB.

`AGENTS.md` и одинаковые наборы `.agents/skills/` / `.claude/skills/` описывают девять workflow: new, DSP, UI, build, test, package, deploy, presets и troubleshoot. Их следует применять только с соответствующей версией SDK и текущей документацией; build и host-simulator test обязательны, а установка на устройство требует отдельного разрешения пользователя.

## Связь

- [Разработка плагинов для MPC](../../../docs/devices/mpc-one-g2/plugin-development.md)
- [Практический маршрут SDK](../../../docs/devices/mpc-one-g2/plugin-builder-sdk.md)
- [Навыки AI-агентов SDK](../../agent-skills/inmusic--mpc-plugin-builder-sdk.md)
- [индекс Akai](README.md)
