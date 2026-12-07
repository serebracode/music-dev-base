---
id: "source-devices-elektron-pencilresearch-midi"
title: "pencilresearch/midi"
url: "https://github.com/pencilresearch/midi"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "commit 215c64e8d3b33e0b248f62f75531b409a002ea2f"
commit: "215c64e8d3b33e0b248f62f75531b409a002ea2f"
license: "NOASSERTION"
license_status: "unknown"
license_notes: "LICENSE не подтверждён; данные reference only до проверки условий"
reuse: "?"
devices: ["digitone-ii"]
topics: ["devices","midi","cc","nrpn","digitone-ii","parameter-mapping"]
monitor: [{"id":"github:pencilresearch/midi","name":"GitHub: pencilresearch/midi","kind":"github","repo":"pencilresearch/midi","files":["README.md","LICENSE","Elektron/Digitone II.csv"],"order":139}]
software: [{"group":"elektron","order":38,"name":"Pencil Research MIDI map","role_ru":"CC/NRPN data/tooling","role_en":"CC/NRPN data/tooling","platform_ru":"Digitone II / MIDI","platform_en":"Digitone II / MIDI","reuse":"?","preview":{"status":"verified-external","source_url":"https://www.elektron.se/explore/digitone-ii","image_url":"https://www.elektron.se/media/2024/10/Digitone-II-fx-600x337.avif","width":600,"height":337,"alt_ru":"Экран Digitone II со страницей эффектов DIGI DELAY FX","alt_en":"Digitone II screen showing the DIGI DELAY FX page","rights":"Manufacturer image from the official product page; external link only, not stored in this repository."}}]
---
# pencilresearch/midi

## Полезные детали

Таблица удобна как импортируемый seed, но каждое поле должно хранить provenance, firmware и verification state. Не смешивать internal p-lock paramId с CC или NRPN.

## Ограничения и следующий шаг

Не отправлять значения на устройство автоматически. Сначала schema validation и controlled read-only comparison.
