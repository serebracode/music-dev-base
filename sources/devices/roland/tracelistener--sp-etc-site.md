---
id: "source-devices-roland-tracelistener-sp-etc-site"
title: "SP-ETC documentation and browser patcher"
url: "https://tracelistener.github.io/SP-ETC/"
source_type: "web-page"
source_status: "unknown"
evidence: "secondary"
verification: "documented"
checked: "2026-11-19"
version: "Sound Generator + Kits v9.53; stock Roland 5.52 APP1; DOOM OS 0.6.1 build ED5E"
commit: null
license: "MIT"
license_status: "unknown"
license_notes: "собственный upstream MIT; DOOM OS и DM-404 attribution сохранены в repository notices; firmware Roland не распространять."
reuse: "A"
devices: ["sp-404mkii"]
topics: ["devices","sp-404mkii","sound-generator","kits","guitar-synth","midi","effects"]
monitor: [{"id":"http:https://tracelistener.github.io/SP-ETC/","name":"SP-ETC: published documentation and browser patcher","kind":"http","url":"https://tracelistener.github.io/SP-ETC/","order":77}]
software: []
---
# SP-ETC documentation and browser patcher

## Важные границы

Patcher работает локально в browser и принимает только чистый firmware 5.52 APP1. Это не автоматическая flash utility. Точный combined build v9.53 upstream не помечает hardware-verified.

## Риск

Делать backup и держать громкость низкой. Hidden effect parameters могут создавать опасный gain/feedback; две известные особенно опасные настройки удалены, но общий риск остаётся.
