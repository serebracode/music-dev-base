---
id: "source-devices-akai-jazzyrhythmer-mpc-sample-rhythmer-os"
title: "jazzyrhythmer/mpc-sample-rhythmer-os"
url: "https://github.com/jazzyrhythmer/mpc-sample-rhythmer-os"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "v0.2.0; main commit c42da620d6789f605080adffb6a8096634d09bc0"
commit: "c42da620d6789f605080adffb6a8096634d09bc0"
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "корневой код AGPL-3.0; состав mixed/copyleft: AGPL-3.0-only, GPL-3.0-only, MIT, OFL и другие component-specific terms. Официальный MPC Sample wordmark имеет отдельные trademark/asset conditions. Перед reuse нужен per-component audit."
reuse: "C"
devices: ["mpc-sample"]
topics: ["devices","mpc-sample","sampler","groovebox","synthesis","generative-sequencing","sound-visualization","embedded-ui"]
monitor: [{"id":"github:jazzyrhythmer/mpc-sample-rhythmer-os","name":"GitHub: jazzyrhythmer/mpc-sample-rhythmer-os","kind":"github","repo":"jazzyrhythmer/mpc-sample-rhythmer-os","files":["README.md","VERSION","LICENSE","THIRD_PARTY_NOTICES.md","docs/SOURCE_LICENSES.md","docs/ARCHITECTURE.md","docs/DESIGN.md","docs/UI_UX_SPEC.md","docs/FINAL_UI_AUDIT.md","docs/SOURCE_SOUND_CHARACTER_KO.md","docs/VERIFICATION.md","docs/BETA_READINESS.md"],"order":142}]
software: [{"group":"akai","order":58,"name":"Rhythmer OS","role_ru":"groovebox, synth/sampler engines, generative sequencing","role_en":"groovebox, synth/sampler engines, generative sequencing","platform_ru":"MPC Sample","platform_en":"MPC Sample","reuse":"C","preview":{"status":"verified-external","source_url":"https://github.com/jazzyrhythmer/mpc-sample-rhythmer-os#readme","image_url":"https://raw.githubusercontent.com/jazzyrhythmer/mpc-sample-rhythmer-os/HEAD/assets/preview/your-first-groove-v4.jpg","width":1280,"height":720,"alt_ru":"Экран создания грува в Rhythmer OS","alt_en":"Rhythmer OS groove-creation screen","rights":"External source preview only; not stored in this repository."}}]
---
# jazzyrhythmer/mpc-sample-rhythmer-os

## Полезные детали

### Архитектура

- Melodee/sample-base сохраняет sampling, sequencing, mixer, effects, project format, device I/O и recovery foundation.
- Project model владеет 16 tracks/patterns; GEN8 и Break создают native patterns вне audio callback.
- VST2/VST3 hosting и armv7 bridge происходят из upstream.
- Validation фиксирует runtime/source hashes, UI states, navigation contexts, plug-in controls, audio matrices и source provenance.

### Визуализация звучания

DESIGN.md описывает двадцать оригинальных engine-specific геометрических скульптур. Их движение питают track meter, held notes, pitch, pan, preset identity и selected kit pad. Upstream прямо указывает, что это **не spectrum, waveform и не per-pad meters**.

Renderer работает на screen thread: cadence 20 Hz, максимум 384 depth-sorted faces и 16 bounded gesture records; audio-thread work, allocations и taps не добавляются. Визуальными референсами названы OP-XY performance graphics и Robert Henke Lumiere, но artwork этих проектов не включён.

Это ценный reference для семантического UI: изображение выражает identity/behavior engine и performance state, а не притворяется измерительным прибором.

### Измерение звука

SOURCE_SOUND_CHARACTER_KO отдельно описывает измерение 2 659 selections при фиксированных note/velocity/gate условиях, диагностику peak, RMS, DC и clipping и повторные long-hold tests. Это хороший пример разделения sound QA и художественной визуализации.

## Ограничения и следующий шаг

Не смешивать MPC Sample с MPC One G2 и не считать software preview аппаратной проверкой. Перед установкой нужны точная модель, recovery path, backup и owner-run test plan. Для повторного использования сначала выбрать конкретный компонент, проверить его SPDX/NOTICE/source pin и совместимость AGPL/GPL всей поставки.

