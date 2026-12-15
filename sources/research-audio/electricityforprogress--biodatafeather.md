---
id: "source-research-audio-electricityforprogress--biodatafeather"
title: "electricityforprogress/BiodataFeather"
url: "https://github.com/electricityforprogress/BiodataFeather"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-15"
version: "upstream repository reviewed; pin commit before reuse"
commit: null
verification_ref: "README and repository structure reviewed; detailed function-level audit remains open"
license: "MIT"
license_status: "unknown"
license_notes: "Verify LICENSE, file headers, dependencies, hardware/assets/data terms at a pinned commit before reuse."
reuse: "?"
devices: []
topics: ["biodata","sonification","biofeedback","firmware","dsp","midi"]
monitor: [{"id":"github:electricityforprogress/BiodataFeather","name":"GitHub: electricityforprogress/BiodataFeather","kind":"github","repo":"electricityforprogress/BiodataFeather","files":["README.md","LICENSE"],"order":503}]
software: [{"order":303,"group":"biodata-sonification","order":10,"name":"electricityforprogress/BiodataFeather","role_ru":"ESP32 Feather biodata device with BLE MIDI and Wi-Fi RTP-MIDI","role_en":"ESP32 Feather biodata device with BLE MIDI and Wi-Fi RTP-MIDI","summary_ru":"ESP32 Feather biodata device with BLE MIDI and Wi-Fi RTP-MIDI. Источник для сравнения аппаратуры, DSP и mapping; не переносить код без проверки лицензии и provenance.","summary_en":"ESP32 Feather biodata device with BLE MIDI and Wi-Fi RTP-MIDI. Use to compare hardware, DSP and mapping; do not copy code without licence and provenance review.","platform_ru":"микроконтроллер/desktop по README; уточнить на pinned commit","platform_en":"microcontroller/desktop per README; verify at pinned commit","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/electricityforprogress/BiodataFeather#readme","image_url":"https://raw.githubusercontent.com/electricityforprogress/BiodataFeather/master/images/BiodataFeather.jpg","alt_ru":"Превью BiodataFeather","alt_en":"BiodataFeather preview","rights":"External source preview only; not stored in this repository.","order":504}}]
---

# electricityforprogress/BiodataFeather

ESP32 Feather biodata device with BLE MIDI and Wi-Fi RTP-MIDI.

## Статус для исследования

Это зарегистрированный первичный источник для [Biodata Sonification](../../docs/research/biodata-sonification/README.md). README недостаточно для утверждений о точной схеме, sampling, статистике или воспроизводимости: следующий шаг — зафиксировать commit/tag, relevant files/functions, license и тестовые данные.
