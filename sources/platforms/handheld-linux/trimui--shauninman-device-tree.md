---
id: "source-platforms-handheld-linux-trimui-shauninman-device-tree"
title: "TrimUI Brick Device Tree (Shaun Inman)"
url: "https://gist.github.com/shauninman/d384d44ddeac7c1687e583b866d3b9d8"
source_type: "source-code"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-30"
version: "Gist created 2024-12-23; viewed 2026-11-30"
commit: null
verification_ref: null
license: "NOASSERTION"
license_status: "unknown"
license_notes: "Условия переиспользования DTS не проверены; только ссылка и технические факты."
reuse: "D"
devices: ["trimui-brick"]
topics: ["platforms","handheld-linux","device-tree","sensors"]
monitor: [{"id":"http:trimui-brick-dts","name":"TrimUI Brick DTS","kind":"http","url":"https://gist.github.com/shauninman/d384d44ddeac7c1687e583b866d3b9d8","order":10000}]
software: []
---

# TrimUI Brick Device Tree (Shaun Inman)

## Полезные детали

Опубликованный DTS для Allwinner A133 содержит отключённую шину `twi1` и отключённые дочерние узлы `allwinner,mir3da` (0x27) и `allwinner,stk3x1x` (0x48). Это конфигурационные записи акселерометра и датчика света/приближения, а не доказательство физического монтажа. Также есть отключённый узел внешнего RTC AT8563 и отключённый touch-controller. Версия штатного firmware и PCB экземпляра не указаны.

## Ограничения

Не включать узлы и не сканировать вслепую I²C. Сопоставить работающий DTB, драйверы и физическую плату конкретного Brick. Магнитометр, GNSS и прочие датчики не подтверждены этим источником. Наличие thermal/RTC узлов не доказывает доступность измерений или wake alarms.
