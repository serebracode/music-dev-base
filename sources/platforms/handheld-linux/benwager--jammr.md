---
id: "source-platforms-handheld-linux-benwager-jammr"
title: "Jammr — Pocket Jam Station"
url: "https://github.com/benwager/jammr"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-09"
version: "v1.0 (2026-11-29); inspected default-branch HEAD"
commit: "680cd83460d72fed947a81bf69d58f1b785e31fc"
license: "MIT"
license_status: "verified"
license_notes: "Root LICENSE: MIT, Ben Wager (2026); preserve copyright and permission notice. assets/NOTICE: Space Mono (OFL-1.1), DejaVu Sans (embedded Bitstream Vera/DejaVu terms); SDL2/SDL2_ttf (zlib, dependency notices). Review individual files, bundled samples/assets and release payload before reuse; no external assets copied."
reuse: "A"
devices: ["anbernic-rg35xx-plus","anbernic-rg35xx-h","anbernic-rg35xx-2024"]
topics: ["handheld-linux","portmaster","sdl2","c99","looper","synthesis","performance-ui","sequencer"]
monitor: [{"id":"github:benwager/jammr","name":"GitHub: benwager/jammr","kind":"github","repo":"benwager/jammr","files":["README.md","CHANGELOG.md","LICENSE","assets/NOTICE","third_party/README.md","Makefile","portmaster/README.md"],"order":191}]
software: [{"group":"handheld","order":111,"name":"Jammr","role_ru":"Карманный инструмент для джема: синтез, 10-дорожечный overdub-лупер, управление кнопками, экспорт WAV.","role_en":"Pocket jam instrument: synthesis, 10-lane overdub looper, button-first controls, WAV export.","platform_ru":"PortMaster / Linux ARM64 / 640×480","platform_en":"PortMaster / Linux ARM64 / 640×480","reuse":"A","preview":{"status":"verified-external","source_url":"https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/docs/screenshots/play.png","image_url":"https://raw.githubusercontent.com/benwager/jammr/680cd83460d72fed947a81bf69d58f1b785e31fc/docs/screenshots/play.png","width":640,"height":480,"alt_ru":"Экран Live Play Jammr","alt_en":"Jammr Live Play screen","rights":"External source preview only; not stored in this repository."}}]
---

# Jammr — Pocket Jam Station

## Полезные детали

- [Репозиторий](https://github.com/benwager/jammr), [README зафиксированного коммита](https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/README.md), [релизы](https://github.com/benwager/jammr/releases), [v1.0](https://github.com/benwager/jammr/releases/tag/v1.0), [Wiki](https://github.com/benwager/jammr/wiki). Релиз v1.0 опубликован 29 ноября 2026 года; пакет `jammr.zip`. HEAD проверен отдельно, не считать его идентичным релизному архиву.
- C99, SDL2 и SDL2_ttf; целевой экран 640×480; PortMaster aarch64. README называет RG35XX+, RG35XX H, RG35XX-2024 и другие совместимые устройства. Инструкции установки для muOS, Knulli, ROCKNIX и ArkOS; desktop build для macOS/Linux. `make port` использует Docker; `make verify` — headless audio/UI self-tests (описано, не запускалось).
- D-pad играет ноты, бас или аккорды в тональности; face buttons и shoulders управляют ударными, эффектами, арпеджиатором и переходами. Bar-locked drop синхронизируется с началом следующего такта. 10 независимых overdub lanes, циклы 2/4/8 тактов; cartridge deck и studio, экспорт WAV и обмен .cart.
- [Лицензия MIT](https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/LICENSE) разрешает использование, модификацию и коммерческое распространение собственного кода при сохранении уведомлений. [assets/NOTICE](https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/assets/NOTICE) и [third_party/README.md](https://github.com/benwager/jammr/blob/680cd83460d72fed947a81bf69d58f1b785e31fc/third_party/README.md) отдельно описывают шрифты Space Mono (OFL-1.1), DejaVu Sans и SDL2/SDL2_ttf (zlib). Лицензии отдельных ресурсов проверять перед переносом.

## Ограничения и следующий шаг

Совместимость с TrimUI Brick/Brick Pro, R36S, RG353V и конкретными образами OS не подтверждена. Проверять ARM64 ABI, SDL, разрешение, раскладку кнопок, audio routing, latency, CPU и стабильность. Бинарный релиз и тесты не запускались; файлы приложения, шрифты и скриншоты в базу не копировались. GitHub monitor отслеживает HEAD, releases, tags, README, LICENSE и дополнительные технические/лицензионные файлы.
