---
id: "source-research-audio-matsunaaa--plant-synth"
title: "matsunaaa/plant-synth"
url: "https://github.com/matsunaaa/plant-synth"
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
monitor: [{"id":"github:matsunaaa/plant-synth","name":"GitHub: matsunaaa/plant-synth","kind":"github","repo":"matsunaaa/plant-synth","files":["README.md","LICENSE"],"order":510}]
software: [{"order":310,"group":"biodata-sonification","order":10,"name":"matsunaaa/plant-synth","role_ru":"ESP32-S3 plant/organic input, smoothing, OLED and USB MIDI","role_en":"ESP32-S3 plant/organic input, smoothing, OLED and USB MIDI","summary_ru":"ESP32-S3 plant/organic input, smoothing, OLED and USB MIDI. Источник для сравнения аппаратуры, DSP и mapping; не переносить код без проверки лицензии и provenance.","summary_en":"ESP32-S3 plant/organic input, smoothing, OLED and USB MIDI. Use to compare hardware, DSP and mapping; do not copy code without licence and provenance review.","platform_ru":"микроконтроллер/desktop по README; уточнить на pinned commit","platform_en":"microcontroller/desktop per README; verify at pinned commit","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/matsunaaa/plant-synth#readme","image_url":"https://github.com/user-attachments/assets/768f448e-a5ef-4002-80d6-ed0364faa79b","alt_ru":"Превью plant-synth","alt_en":"plant-synth preview","rights":"External source preview only; not stored in this repository.","order":511}}]
---

# matsunaaa/plant-synth

ESP32-S3 plant/organic input, smoothing, OLED and USB MIDI.

## Статус для исследования

Это зарегистрированный первичный источник для [Biodata Sonification](../../docs/research/biodata-sonification/README.md). README недостаточно для утверждений о точной схеме, sampling, статистике или воспроизводимости: следующий шаг — зафиксировать commit/tag, relevant files/functions, license и тестовые данные.
