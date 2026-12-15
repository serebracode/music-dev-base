---
id: "source-research-audio-toonhuysmans--pocket-scion-synth"
title: "toonhuysmans/pocket-scion-synth"
url: "https://github.com/toonhuysmans/pocket-scion-synth"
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
monitor: [{"id":"github:toonhuysmans/pocket-scion-synth","name":"GitHub: toonhuysmans/pocket-scion-synth","kind":"github","repo":"toonhuysmans/pocket-scion-synth","files":["README.md","LICENSE"],"order":519}]
software: [{"order":319,"group":"biodata-sonification","order":10,"name":"toonhuysmans/pocket-scion-synth","role_ru":"RP2040 clean-room sensor-driven polyphonic synth with Euclidean lanes, PRA32-U and PIO/DMA","role_en":"RP2040 clean-room sensor-driven polyphonic synth with Euclidean lanes, PRA32-U and PIO/DMA","summary_ru":"RP2040 clean-room sensor-driven polyphonic synth with Euclidean lanes, PRA32-U and PIO/DMA. Источник для сравнения аппаратуры, DSP и mapping; не переносить код без проверки лицензии и provenance.","summary_en":"RP2040 clean-room sensor-driven polyphonic synth with Euclidean lanes, PRA32-U and PIO/DMA. Use to compare hardware, DSP and mapping; do not copy code without licence and provenance review.","platform_ru":"микроконтроллер/desktop по README; уточнить на pinned commit","platform_en":"microcontroller/desktop per README; verify at pinned commit","reuse":"?","preview":{"status":"verified-external","source_url":"https://github.com/toonhuysmans/pocket-scion-synth#readme","image_url":"https://img.youtube.com/vi/5qdIYkmIK2Y/maxresdefault.jpg","alt_ru":"Превью pocket-scion-synth","alt_en":"pocket-scion-synth preview","rights":"External source preview only; not stored in this repository.","order":520}}]
---

# toonhuysmans/pocket-scion-synth

RP2040 clean-room sensor-driven polyphonic synth with Euclidean lanes, PRA32-U and PIO/DMA.

## Статус для исследования

Это зарегистрированный первичный источник для [Biodata Sonification](../../docs/research/biodata-sonification/README.md). README недостаточно для утверждений о точной схеме, sampling, статистике или воспроизводимости: следующий шаг — зафиксировать commit/tag, relevant files/functions, license и тестовые данные.
