---
id: "source-platforms-handheld-linux-tortos-repo"
title: "TortOS"
url: "https://github.com/ericreinsmidt/TortOS"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-21"
version: "v2.2.1 (2026-11-14)"
commit: null
verification_ref: null
license: "GPL-3.0-or-later"
license_status: "mixed"
license_notes: "TortOS code GPL-3.0-or-later; diatom MPL-2.0, emulator cores retain individual terms, including non-commercial restrictions. Do not assume compiled firmware is freely resellable."
reuse: "B"
devices: ["trimui-brick","trimui-brick-hammer"]
topics: ["platforms","trimui-brick","handheld-linux","operating-system","sd-boot","emmc-research"]
monitor: [{"id":"github:ericreinsmidt/tortos","name":"GitHub: ericreinsmidt/TortOS","kind":"github","repo":"ericreinsmidt/TortOS","files":["README.md","LICENSE"],"order":161}]
software: [{"group":"handheld","order":99,"name":"TortOS","role_ru":"Минимальная игровая Linux-ОС с музыкальным плеером Muse; загрузка с microSD","role_en":"Minimal gaming Linux OS with Muse player; microSD boot","platform_ru":"TrimUI Brick / Brick Hammer / GKD Pixel 2","platform_en":"TrimUI Brick / Brick Hammer / GKD Pixel 2","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/ericreinsmidt/TortOS#readme","image_url":"https://raw.githubusercontent.com/ericreinsmidt/TortOS/HEAD/res/readme/turtle.png","width":571,"height":416,"alt_ru":"Логотип TortOS","alt_en":"TortOS logo","rights":"External source preview only; not stored in this repository."}}]
---

# TortOS

## Проверенное по источнику

На 2026-11-21 последняя проверенная версия — **2.2.1 (14 ноября 2026)**. Самостоятельная прошивка на основе минимального Linux **plastron / Buildroot**, предназначенная для TrimUI Brick, Brick Hammer и GKD Pixel 2. Запускается с **microSD**, не меняет заводскую систему во внутренней eMMC Brick. При извлечении карты возвращается заводская загрузка.

Включает интерфейс для эмуляторов, игровые сохранения, аудиоплеер Muse (музыка и аудиокниги), передачу файлов по Wi-Fi и USB. Автор заявляет выход в интерфейс примерно за 1,9 секунды на Brick (см. plastron). Системный rootfs минимален и read-only; это **не Debian**, штатного `apt` нет. Публичная обычная сборка не включает SSH-сервер; документация plastron предусматривает его для собственной сборки с SSH-ключом.

## Ограничения для music-dev-base

Нет штатной интеграции PortMaster и универсального магазина Linux-пакетов; запуск собственных синтезаторов/трекеров означает cross-build, интеграцию запуска и проверку SDL2/ALSA на конкретном образе. Возможность проигрывать музыку в Muse не доказывает USB capture или USB MIDI.

**eMMC:** официальная процедура установки TortOS во внутреннюю память Brick не документирована. Карточку [TortOS Installer](tortos--installer.md) не дублировать: это отдельный установщик, а не сама ОС.

## Сверка

[README](https://github.com/ericreinsmidt/TortOS) · [релизы](https://github.com/ericreinsmidt/TortOS/releases) · [сборка](https://github.com/ericreinsmidt/TortOS/blob/main/docs/building.md). Статус — documented; собственный аппаратный тест не проводился.
