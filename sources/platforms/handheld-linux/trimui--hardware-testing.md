---
id: "source-platforms-handheld-linux-trimui-hardware-testing"
title: "TrimUI Brick Hardware Testing (big-due)"
url: "https://github.com/big-due/TrimUI-Brick-Hardware-Testing"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "external-report"
checked: "2026-11-30"
version: "main; Board rev 1.0, date code 2024-09-30"
commit: "1e4b26bd8cb5a567a756ee446462c6c0d24c1907"
verification_ref: null
license: "MIT"
license_status: "verified"
license_notes: "LICENSE прочитан: MIT, copyright 2025 big-due; сторонние изображения и компоненты проверять отдельно."
reuse: "A"
devices: ["trimui-brick"]
topics: ["platforms","handheld-linux","power","thermal","uart"]
monitor: [{"id":"github:big-due/trimui-brick-hardware-testing","name":"GitHub: big-due/TrimUI-Brick-Hardware-Testing","kind":"github","repo":"big-due/TrimUI-Brick-Hardware-Testing","files":["README.md","LICENSE","Brick Hardware Debug.md","Brick Thermal Testing.md","TrimUI Brick Current Consumption and Thermal Data.md"],"order":10001}]
software: []
---

# TrimUI Brick Hardware Testing (big-due)

## Полезные детали

Автор измерял потребление и нагрев TG3040 (3000 mAh), NextUI 4.3.10/4.3.15 и stock OS 1.06, лабораторным источником питания, мультиметром, осциллографом и тепловизором. В его конфигурации верхняя RGB-панель заметно увеличивала расход энергии; все RGB вместе могли сократить автономность более чем наполовину. Это не универсальный коэффициент.

[Hardware Debug](https://github.com/big-due/TrimUI-Brick-Hardware-Testing/blob/main/Brick%20Hardware%20Debug.md): testpoints TX/RX и GND, UART 3.3 V; автор наблюдал kernel log, console и ttyS0. Не подключать 5 V TTL или RS-232; модификация платы не входит в эту задачу.

## Ограничения

Результаты относятся к экземпляру автора и указанным версиям. Для музыкального приложения измерить потребление при одинаковой яркости, LED duty cycle, DSP, аудиомаршруте и governor. Не переносить результаты на Brick Pro.
