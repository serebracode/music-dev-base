---
id: "source-devices-roland-nickpetty-dm-404"
title: "nickpetty/dm-404"
url: "https://github.com/nickpetty/dm-404"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-17"
version: "README называет Roland System Program 5.52; firmware не включён, пользователь предоставляет свою копию."
commit: null
verification_ref: "blob:6f6269cedeee3e7c49c44f3a9fcec39c6077eff5"
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "части имеют разные лицензии (GPL/AGPL/MIT/LGPL); проверять LICENSES перед любым повторным использованием."
reuse: "?"
devices: ["sp-404mkii"]
topics: ["devices","roland","sp-404mkii","qemu","firmware-research","emulator","vst3"]
monitor: [{"id":"github:nickpetty/dm-404","name":"GitHub: nickpetty/dm-404","kind":"github","repo":"nickpetty/dm-404","files":["README.md","CHANGELOG.md","LICENSE"],"order":35}]
software: [{"group":"roland","order":51,"name":"dm-404","role_ru":"firmware emulator and VST3 link","role_en":"firmware emulator and VST3 link","platform_ru":"QEMU, desktop, DAW","platform_en":"QEMU, desktop, DAW","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/nickpetty/dm-404#readme","image_url":"https://raw.githubusercontent.com/nickpetty/dm-404/HEAD/frontend/Resources/icon.png","width":1024,"height":1024,"alt_ru":"Логотип dm-404","alt_en":"dm-404 logo","rights":"External source preview only; not stored in this repository."}}]
---
# nickpetty/dm-404

## Полезное

Подходит для наблюдения UI, MIDI, storage и testing hypotheses без записи в физическое устройство. Эмуляция не равна аппаратной верификации, особенно для USB audio/MIDI и encrypted effects firmware.

## Связь

- [Исследовательские инструменты SP-404MKII](../../../docs/devices/sp-404mkii/research-tools.md)
- [индекс Roland](README.md)
