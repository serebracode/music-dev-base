---
id: "source-devices-akai-keremimo-melodee-sample"
title: "keremimo/melodee-sample"
url: "https://github.com/keremimo/melodee-sample"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "f11466589c7d28a3dd386c15a30743a6abc23fa3 (2026-11-18)."
commit: "f11466589c7d28a3dd386c15a30743a6abc23fa3"
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "AGPL-3.0-only для Melodee; JUCE используется по AGPLv3; fonts — SIL OFL 1.1; logo/backdrop boot animation не покрыты AGPL."
reuse: "B"
devices: ["mpc-one-g2","mpc-sample"]
topics: ["devices"]
monitor: [{"id":"github:keremimo/melodee-sample","name":"GitHub: keremimo/melodee-sample","kind":"github","repo":"keremimo/melodee-sample","files":["README.md","LICENSE","THIRD_PARTY.md","AGENTS.md","docs/GUIDE.md","docs/MELODEE.md","docs/LOOPER.md","docs/MIDI_TRACKS.md"],"order":144}]
software: [{"group":"akai","order":55,"name":"Melodee","role_ru":"groovebox, sampler, synth/plug-in host, sequencer","role_en":"groovebox, sampler, synth/plug-in host and sequencer","platform_ru":"MPC Sample 1.3.0.12","platform_en":"MPC Sample 1.3.0.12","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/keremimo/melodee-sample#readme","image_url":"https://raw.githubusercontent.com/keremimo/melodee-sample/HEAD/docs/images/guide/screen.png","width":2320,"height":1160,"alt_ru":"Melodee: окно с волной и MPC Sample","alt_en":"Melodee: waveform window and the MPC Sample","rights":"External source preview only; not stored in this repository."}}]
---
# keremimo/melodee-sample

## Что содержит

Melodee объединяет 16 tracks, patterns/sequences/song, kits и keygroups, sampling/chop/stems, audio/MIDI tracks, looper, mixer и plug-in chains. Заявлен host для VST3, LV2, CLAP, Open MPC и VST2 на ARM Linux, включая 32-bit bridge, latency compensation, presets и project state.

Особенно полезны `docs/GUIDE.md`, `docs/MELODEE.md`, design notes для looper/MIDI tracks, page previews, тесты, release checks и разделение app/runtime через submodule `sample-base`. Это глубокий reference по groovebox workflow, малому экрану, hardware controls и plug-in hosting.

## Границы и безопасность

- Это **MPC Sample**, а не MPC One G2; совместимость между устройствами не переносить.
- Перед установкой требуется backup карты. Автор предупреждает о beta-состоянии и привязке к точной firmware.
- Не архивировать release binaries или чужие assets без отдельной проверки прав.
- Заимствование кода требует AGPL-compatible продукта и полного dependency/asset audit.

## Связи

- [Индекс Akai](README.md)
- [Примеры музыкального ПО](../../../docs/software-examples/README.md)
- [Лицензии и доноры](../../../docs/software-examples/licensing-and-donors.md)

