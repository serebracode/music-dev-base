---
id: "source-platforms-handheld-linux-chaos-repo"
title: "ChaOS"
url: "https://github.com/SkyWalker541/ChaOS"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-21"
version: "v2.7.5 (2026-11-21)"
commit: null
verification_ref: null
license: "GPL-3.0-or-later"
license_status: "mixed"
license_notes: "Original ChaOS changes and TortOS base GPL-3.0-or-later; third-party components and emulator cores have separate licences, including non-commercial cores. v2.7.5 declares TortOS 2.2.0 as its upstream base."
reuse: "B"
devices: ["trimui-brick","trimui-brick-hammer"]
topics: ["platforms","trimui-brick","handheld-linux","operating-system","sd-boot","emmc-research"]
monitor: [{"id":"github:skywalker541/chaos","name":"GitHub: SkyWalker541/ChaOS","kind":"github","repo":"SkyWalker541/ChaOS","files":["README.md","LICENSE"],"order":163}]
software: [{"group":"handheld","order":101,"name":"ChaOS","role_ru":"Расширение TortOS: PortMaster, PICO-8 и дополнительные игровые сервисы","role_en":"TortOS-derived firmware with PortMaster, PICO-8 and additional gaming services","platform_ru":"TrimUI Brick / Brick Hammer","platform_en":"TrimUI Brick / Brick Hammer","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/SkyWalker541/ChaOS#readme","image_url":"https://raw.githubusercontent.com/SkyWalker541/ChaOS/HEAD/res/logo/splash.png","width":1024,"height":768,"alt_ru":"Логотип ChaOS","alt_en":"ChaOS logo","rights":"External source preview only; not stored in this repository."}}]
---

# ChaOS

## Проверенное по источнику

На 2026-11-21 последний релиз — **v2.7.5** (21 ноября 2026). Открытый **fork TortOS**, использует plastron и альтернативную сборку diatom. В отличие от базовой TortOS, добавляет **PortMaster** с загрузкой runtimes, поддержку PICO-8, игровые shaders/overlays, cheats, RomM/Syncthing, дополнительные меню, PS1 и обновления.

Готовый релиз представляет **образ для microSD** TrimUI Brick / Brick Hammer. Это **не установка во внутреннюю eMMC** и не Debian с `apt`. В notes v2.7.5 проект прямо называет базовой **TortOS 2.2.0**, несмотря на доступность отдельного релиза TortOS 2.2.1: версии нельзя приравнивать.

## Для музыкальных инструментов

PortMaster облегчает доставку приложения и зависимостей в сравнении с чистой TortOS, но наличие PortMaster не подтверждает совместимость ECHOFIELD, RHYTHM, GrainBrick или USB MIDI/audio на конкретном build. Проверять libc/SDL2, ALSA PCM, controller mapping и storage для каждого port.

Лицензия оригинальных изменений GPL-3.0-or-later; **некоторые эмуляторные ядра запрещают коммерческое использование**. Код и полный firmware image имеют разные ограничения на переиспользование.

## Сверка

[README](https://github.com/SkyWalker541/ChaOS) · [релизы](https://github.com/SkyWalker541/ChaOS/releases). Статус — documented, не device-verified.
