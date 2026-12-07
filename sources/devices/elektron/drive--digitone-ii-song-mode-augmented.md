---
id: "source-devices-elektron-drive-digitone-ii-song-mode-augmented"
title: "Digitone II Song Mode Augmented"
url: "https://drive.google.com/drive/folders/1lHITVQyN-6WfukuyOpDpTe7YVhacoBhM"
source_type: "release"
source_status: "unknown"
evidence: "primary"
verification: "locally-verified"
checked: "2026-11-21"
version: "declared base: Digitone II OS 1.10E"
commit: null
verification_ref: "SHA-256 ddcb29914a75b3283ff8d92474c66095c4fc947a107e9c95228b6bcfbd5f21b3; static SysEx/ELE3 inspection and container integrity checks on 2026-11-21"
license: "NOASSERTION"
license_status: "missing"
license_notes: "No licence or redistribution permission is provided. It is an Elektron-derived experimental firmware image, not reusable code or a distributable artifact."
reuse: "D"
devices: ["digitone-ii"]
topics: ["firmware","digitone-ii","song-mode","sequencer","midi"]
monitor: [{"id":"http:drive-digitone-ii-song-mode-augmented","name":"Google Drive: Digitone II Song Mode Augmented","kind":"http","url":"https://drive.google.com/drive/folders/1lHITVQyN-6WfukuyOpDpTe7YVhacoBhM","order":158}]
software: [{"group":"elektron","order":41,"name":"DN2 Song Mode Augmented","role_ru":"экспериментальная firmware: расширения Song Mode","role_en":"experimental firmware: Song Mode extensions","platform_ru":"Digitone II; заявленная база OS 1.10E","platform_en":"Digitone II; declared OS 1.10E base","reuse":"D","preview":{"status":"verified-external","source_url":"https://www.elektron.se/explore/digitone-ii","image_url":"https://www.elektron.se/media/2024/10/Digitone-II-fx-600x337.avif","width":600,"height":337,"alt_ru":"Экран Digitone II со страницей эффектов DIGI DELAY FX","alt_en":"Digitone II screen showing the DIGI DELAY FX page","rights":"Manufacturer image from the official product page; external link only, not stored in this repository."}}]
---
# Digitone II Song Mode Augmented

## Что заявлено и что проверено

README называет image экспериментальным и прямо говорит, что он не был validated на physical Digitone II. Заявленные функции: Song Row `TRN` от −36 до +36 для audio и sequenced MIDI notes/chords, `OFS` 0–20 steps, per-row forward/reverse direction, global/per-row tempo до 500 BPM и auto-scroll Song Mode.

Файл статически прочитан как Elektron SysEx/ELE3, product code 52 (Digitone II), build `0050/1.10E`. Transport packets, content checksum, section stream sums и HMAC trailer согласованы; образ укладывается в 2 MiB update buffer, используемый проверяющим инструментом.

## Граница

Никакого flashing, boot или device test не выполнялось. Целостность контейнера не доказывает безопасность функций. Сначала backup/recovery plan и отдельный тест на устройстве; сам SYX не архивируется в репозитории.
