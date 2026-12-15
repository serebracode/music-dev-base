---
id: "source-research-audio-hook-365--plantpulse-hardware"
title: "hook-365/plantpulse-hardware"
url: "https://github.com/hook-365/plantpulse-hardware"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-15"
version: "upstream repository reviewed; pin commit before reuse"
commit: null
verification_ref: "README and repository structure reviewed; detailed function-level audit remains open"
license: "NOASSERTION"
license_status: "unknown"
license_notes: "Verify LICENSE, file headers, dependencies, hardware/assets/data terms at a pinned commit before reuse."
reuse: "?"
devices: []
topics: ["biodata","sonification","biofeedback","firmware","dsp","midi"]
monitor: [{"id":"github:hook-365/plantpulse-hardware","name":"GitHub: hook-365/plantpulse-hardware","kind":"github","repo":"hook-365/plantpulse-hardware","files":["README.md","LICENSE"],"order":506}]
software: [{"order":306,"group":"biodata-sonification","order":10,"name":"hook-365/plantpulse-hardware","role_ru":"ESP32 + ADS1115 differential millivolt sensor and MQTT raw stream","role_en":"ESP32 + ADS1115 differential millivolt sensor and MQTT raw stream","summary_ru":"ESP32 + ADS1115 differential millivolt sensor and MQTT raw stream. Источник для сравнения аппаратуры, DSP и mapping; не переносить код без проверки лицензии и provenance.","summary_en":"ESP32 + ADS1115 differential millivolt sensor and MQTT raw stream. Use to compare hardware, DSP and mapping; do not copy code without licence and provenance review.","platform_ru":"микроконтроллер/desktop по README; уточнить на pinned commit","platform_en":"microcontroller/desktop per README; verify at pinned commit","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/hook-365/plantpulse-hardware#readme","image_url":"https://raw.githubusercontent.com/hook-365/plantpulse-hardware/main/images/plantpulse-diagram.png","alt_ru":"Превью plantpulse-hardware","alt_en":"plantpulse-hardware preview","rights":"External source preview only; not stored in this repository.","order":507}}]
---

# hook-365/plantpulse-hardware

ESP32 + ADS1115 differential millivolt sensor and MQTT raw stream.

## Статус для исследования

Это зарегистрированный первичный источник для [Biodata Sonification](../../docs/research/biodata-sonification/README.md). README недостаточно для утверждений о точной схеме, sampling, статистике или воспроизводимости: следующий шаг — зафиксировать commit/tag, relevant files/functions, license и тестовые данные.
