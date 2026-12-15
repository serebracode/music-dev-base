---
id: "source-research-audio-luminis-foundation--mycosense"
title: "luminis-foundation/mycosense"
url: "https://github.com/luminis-foundation/mycosense"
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
monitor: [{"id":"github:luminis-foundation/mycosense","name":"GitHub: luminis-foundation/mycosense","kind":"github","repo":"luminis-foundation/mycosense","files":["README.md","LICENSE"],"order":509}]
software: [{"order":309,"group":"biodata-sonification","order":10,"name":"luminis-foundation/mycosense","role_ru":"ESP32/Pi monitoring scaffold with rolling windows, FFT, entropy and dashboard","role_en":"ESP32/Pi monitoring scaffold with rolling windows, FFT, entropy and dashboard","summary_ru":"ESP32/Pi monitoring scaffold with rolling windows, FFT, entropy and dashboard. Источник для сравнения аппаратуры, DSP и mapping; не переносить код без проверки лицензии и provenance.","summary_en":"ESP32/Pi monitoring scaffold with rolling windows, FFT, entropy and dashboard. Use to compare hardware, DSP and mapping; do not copy code without licence and provenance review.","platform_ru":"микроконтроллер/desktop по README; уточнить на pinned commit","platform_en":"microcontroller/desktop per README; verify at pinned commit","reuse":"?","preview":{"status":"pending","source_url":"https://github.com/luminis-foundation/mycosense","image_url":null,"alt_ru":"Тизер mycosense пока не проверен","alt_en":"mycosense teaser pending","rights":"No image copied; inspect a rights-cleared preview before adding one.","order":510}}]
---

# luminis-foundation/mycosense

ESP32/Pi monitoring scaffold with rolling windows, FFT, entropy and dashboard.

## Статус для исследования

Это зарегистрированный первичный источник для [Biodata Sonification](../../docs/research/biodata-sonification/README.md). README недостаточно для утверждений о точной схеме, sampling, статистике или воспроизводимости: следующий шаг — зафиксировать commit/tag, relevant files/functions, license и тестовые данные.
