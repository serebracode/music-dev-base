---
id: "source-agent-skills-web-audio-skill"
title: "web-audio skill"
url: "https://github.com/ouestlabs/audio-ui/blob/76526fb40e387884934c4c928f997fca92393451/skills/web-audio/SKILL.md"
source_type: "skill"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "v1.2.1; repository commit 76526fb40e387884934c4c928f997fca92393451"
commit: "76526fb40e387884934c4c928f997fca92393451"
license: "MIT"
license_status: "verified"
license_notes: "MIT по repository LICENSE."
reuse: "A"
devices: []
topics: ["agent-skills","software-development","web-audio","dsp-integration","midi"]
monitor: []
software: []
---
# web-audio skill

## Полезные детали

Особенно полезен для meters, spectrum, waveform, microphone, MIDI и playhead: данные audio-rate/render-rate не должны вызывать React render на каждый frame.

## Устаревание и безопасное применение

Проверять browser support, autoplay policy, AudioWorklet/WASM architecture и target latency на реальном host.
