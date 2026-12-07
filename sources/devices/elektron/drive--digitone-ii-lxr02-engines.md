---
id: "source-devices-elektron-drive-digitone-ii-lxr02-engines"
title: "Digitone II OS 1.10E LXR-02 Engines v1.0"
url: "https://drive.google.com/drive/folders/1K0pqZJYtcNvYrEzG1dU0sNei9aRC2uOd"
source_type: "release"
source_status: "unknown"
evidence: "primary"
verification: "locally-verified"
checked: "2026-11-21"
version: "v1.0; declared base: Digitone II OS 1.10E"
commit: null
verification_ref: "SHA-256 242becc452e8b364f3776da222484a245bef6576853fb1f17fc2ba5a9fc1434b; static SysEx/ELE3 inspection and container integrity checks on 2026-11-21"
license: "LicenseRef-Mixed-Proprietary-Firmware-GPL-Claim"
license_status: "mixed"
license_notes: "The README claims engine ports from Erica Synths LXR-02 GPL-3.0 code, but the claimed source/ directory is not in the shared folder. The distributed Elektron-derived firmware has no demonstrated redistribution or reuse permission."
reuse: "D"
devices: ["digitone-ii"]
topics: ["firmware","digitone-ii","synthesizer","drum-synthesis","reverse-engineering"]
monitor: [{"id":"http:drive-digitone-ii-lxr02-engines","name":"Google Drive: Digitone II LXR-02 Engines","kind":"http","url":"https://drive.google.com/drive/folders/1K0pqZJYtcNvYrEzG1dU0sNei9aRC2uOd","order":157}]
software: [{"group":"elektron","order":40,"name":"DN2 LXR-02 Engines v1.0","role_ru":"неофициальная firmware: четыре drum machines","role_en":"unofficial firmware: four drum machines","platform_ru":"Digitone II; заявленная база OS 1.10E","platform_en":"Digitone II; declared OS 1.10E base","reuse":"D","preview":{"status":"verified-external","source_url":"https://www.elektron.se/explore/digitone-ii","image_url":"https://www.elektron.se/media/2024/10/Digitone-II-machines-600x337.avif","width":600,"height":337,"alt_ru":"Elektron Digitone II","alt_en":"Elektron Digitone II","rights":"Manufacturer image from the official product page; external link only, not stored in this repository."}}]
---
# Digitone II OS 1.10E LXR-02 Engines v1.0

## Что подтверждено

README заявляет четыре машины рядом со stock Swarmer: Drum, Snare, Cymbal/Clap и HiHat. Для них заявлены четыре parameter pages; voice allocation — одна voice на track, а unison/chords сохраняют все voices. Указаны риски DSP overload, отсутствие samples/global sample rate и возможная несовместимость проектов при возврате к более старой 1.10E.

Файл — Elektron SysEx с контейнером ELE3 для product code 52 (Digitone II), build `0050/1.10E`. Статическая проверка transport checksums, content checksum, section stream sums и HMAC trailer прошла. Образ укладывается в заявленный инструментом 2 MiB update buffer.

## Ограничения

Проверка выполнялась только локально и без устройства. Инструмент `dnfw` сообщил, что MAIN OS и blob выходят за его configured compression-window limits; это compatibility warning анализатора, а не вывод о bootability. Нельзя flash/install без собственного backup и device-validation plan. Прошивка и её производные не хранятся в базе.
