---
id: "source-research-audio-mtg-jamendo"
title: "MTG-Jamendo Dataset"
url: "https://mtg.github.io/mtg-jamendo-dataset/"
source_type: "dataset"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "страница проверена 2026-11-19"
commit: null
license: "NOASSERTION"
license_status: "unknown"
license_notes: "треки имеют индивидуальные Creative Commons лицензии; metadata/scripts и каждый audio item проверять отдельно"
reuse: "?"
devices: []
topics: ["research-audio","research","dataset","autotagging","mood","instrument","genre"]
monitor: [{"id":"http:https://mtg.github.io/mtg-jamendo-dataset/","name":"Research: MTG-Jamendo Dataset","kind":"http","url":"https://mtg.github.io/mtg-jamendo-dataset/","order":135}]
software: []
---
# MTG-Jamendo Dataset

## Полезные детали

Хорош для проверки общих audio tagging pipelines и предотвращения утечки по артистам благодаря готовым splits. Для тембра понадобится более узкая разметка.

## Ограничения и следующий шаг

Не импортировать аудио автоматически. Сохранять track-level attribution и лицензию.
