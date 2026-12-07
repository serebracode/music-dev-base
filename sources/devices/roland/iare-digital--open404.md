---
id: "source-devices-roland-iare-digital-open404"
title: "iare-digital/open404"
url: "https://github.com/iare-digital/open404"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-17"
version: "авторы заявляют тестирование на SP-404MKII firmware 5.51; это не доказывает совместимость с 5.50/5.52 или будущими версиями."
commit: null
license: "MIT"
license_status: "verified"
license_notes: "MIT по README; перед переносом частей кода сверить LICENSE и зависимости."
reuse: "?"
devices: ["sp-404mkii"]
topics: ["devices","roland","sp-404mkii","usb-cdc-acm","project","sample","midi","reverse-engineering"]
monitor: [{"id":"github:iare-digital/open404","name":"GitHub: iare-digital/open404","kind":"github","repo":"iare-digital/open404","files":["README.md","CHANGELOG.md","LICENSE"],"order":34}]
software: [{"group":"roland","order":50,"name":"open404","role_ru":"USB protocol, backup and format toolkit","role_en":"USB protocol, backup and format toolkit","platform_ru":"desktop / SP-404MKII","platform_en":"desktop / SP-404MKII","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/iare-digital/open404#readme","image_url":"https://raw.githubusercontent.com/iare-digital/open404/HEAD/docs/assets/social-preview.jpg","width":1280,"height":640,"alt_ru":"Заставка open404","alt_en":"open404 title art","rights":"External source preview only; not stored in this repository."}}]
---
# iare-digital/open404

## Полезное

README описывает USB CDC-ACM protocol, Kaitai schemas, PCAP-based tests, WAV I/O, project backup/restore и MIDI constants. Это сильный источник гипотез, corpus и read-only tooling; write operations требуют отдельного аппаратного теста.

## Связь

- [SP-404MKII USB, проекты и форматы](../../../docs/devices/sp-404mkii/usb-projects.md)
- [индекс Roland](README.md)
