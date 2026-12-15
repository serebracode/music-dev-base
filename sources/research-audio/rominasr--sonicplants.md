---
id: "source-research-audio-rominasr--sonicplants"
title: "RominaSR/SonicPlants"
url: "https://github.com/RominaSR/SonicPlants"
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
monitor: [{"id":"github:RominaSR/SonicPlants","name":"GitHub: RominaSR/SonicPlants","kind":"github","repo":"RominaSR/SonicPlants","files":["README.md","LICENSE"],"order":517}]
software: [{"order":317,"group":"biodata-sonification","order":10,"name":"RominaSR/SonicPlants","role_ru":"UDP biosignal receiver, moving-window visualization, CSV and MIDI","role_en":"UDP biosignal receiver, moving-window visualization, CSV and MIDI","summary_ru":"UDP biosignal receiver, moving-window visualization, CSV and MIDI. Источник для сравнения аппаратуры, DSP и mapping; не переносить код без проверки лицензии и provenance.","summary_en":"UDP biosignal receiver, moving-window visualization, CSV and MIDI. Use to compare hardware, DSP and mapping; do not copy code without licence and provenance review.","platform_ru":"микроконтроллер/desktop по README; уточнить на pinned commit","platform_en":"microcontroller/desktop per README; verify at pinned commit","reuse":"?","preview":{"status":"pending","source_url":"https://github.com/RominaSR/SonicPlants","image_url":null,"alt_ru":"Тизер SonicPlants пока не проверен","alt_en":"SonicPlants teaser pending","rights":"No image copied; inspect a rights-cleared preview before adding one.","order":518}}]
---

# RominaSR/SonicPlants

UDP biosignal receiver, moving-window visualization, CSV and MIDI.

## Статус для исследования

Это зарегистрированный первичный источник для [Biodata Sonification](../../docs/research/biodata-sonification/README.md). README недостаточно для утверждений о точной схеме, sampling, статистике или воспроизводимости: следующий шаг — зафиксировать commit/tag, relevant files/functions, license и тестовые данные.
