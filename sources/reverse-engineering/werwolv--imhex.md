---
id: "source-reverse-engineering-werwolv-imhex"
title: "WerWolv/ImHex"
url: "https://imhex.werwolv.net/"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-15"
version: "current upstream documentation and repository"
commit: null
verification_ref: "official site, upstream README and GPL LICENSE reviewed"
license: "GPL-2.0-only"
license_status: "verified"
license_notes: "Core repository is GPL-2.0-only; bundled libraries, patterns, plugins and signatures may have separate terms."
reuse: "C"
devices: []
topics: ["firmware","reverse-engineering","hex-editor","binary-analysis","patterns","visualization"]
monitor: [{"id":"github:WerWolv/ImHex","name":"GitHub: WerWolv/ImHex","kind":"github","repo":"WerWolv/ImHex","files":["README.md","LICENSE","resources","plugins"],"order":522},{"id":"http:imhex","name":"ImHex official site","kind":"http","url":"https://imhex.werwolv.net/","order":2}]
software: [{"order":322,"group":"firmware-analysis","order":3,"name":"ImHex","role_ru":"hex-редактор и интерактивный binary-analysis инструмент","role_en":"hex editor and interactive binary-analysis tool","summary_ru":"GPL-2.0-only hex editor для reverse engineers: просмотр и разметка бинарных данных, pattern language, визуализация структур и интерактивное исследование образа. Силен для ручного сопоставления offsets, fields и hardware formats после Binwalk.","summary_en":"GPL-2.0-only hex editor for reverse engineers: binary inspection, pattern language, structure visualization and interactive image exploration. Useful for mapping offsets, fields and hardware formats after Binwalk.","platform_ru":"Windows/Linux/macOS; desktop GUI","platform_en":"Windows/Linux/macOS; desktop GUI","reuse":"C","preview":{"status":"verified-external","source_url":"https://imhex.werwolv.net/","image_url":"https://raw.githubusercontent.com/WerWolv/ImHex/master/resources/dist/common/logo/ImHexLogoSVGBG.svg","alt_ru":"Логотип ImHex","alt_en":"ImHex logo","rights":"External source preview only; not stored in this repository.","order":523}}]
---

# WerWolv/ImHex

ImHex — desktop hex editor для reverse engineers с pattern language, визуализацией структур и интерактивной разметкой бинарных данных.

## Для базы

Применять для ручной проверки offsets и полей, описания неизвестных форматов, сопоставления структур и визуального контроля результатов Binwalk/Ghidra. Сохранять pattern-файлы, offsets и версии инструмента рядом с исследованием.

## Ограничения

GPL-2.0 распространяется на ImHex; плагины, libraries, signatures и исследуемые образы могут иметь отдельные условия. Не считать визуальную интерпретацию доказательством без проверки на нескольких образах.
