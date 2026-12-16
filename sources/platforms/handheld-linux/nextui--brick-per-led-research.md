---
id: "source-platforms-handheld-linux-nextui-brick-per-led-research"
title: "TrimUI Brick — Per-LED Hardware (NextUI LED'oh)"
url: "https://github.com/ericreinsmidt/nextui-ledoh/blob/main/trimui_brick_led_research.md"
source_type: "documentation"
source_status: "unknown"
evidence: "primary"
verification: "external-report"
checked: "2026-11-30"
version: "2026-05-07/08; Stock (stable NextUI), as reported"
commit: "bee2a356bc81155915021104a0c435e4b951bf9b"
verification_ref: "blob:58ee0a49c2266eea87aee1332d33197254ba9934"
license: "NOASSERTION"
license_status: "unknown"
license_notes: "Лицензия на исследование и скрипты не проверена; пересказ фактов, без копирования кода."
reuse: "D"
devices: ["trimui-brick"]
topics: ["platforms","handheld-linux","leds","sysfs"]
monitor: [{"id":"github:ericreinsmidt/nextui-ledoh","name":"GitHub: ericreinsmidt/nextui-ledoh","kind":"github","repo":"ericreinsmidt/nextui-ledoh","files":["README.md","LICENSE","trimui_brick_led_research.md"],"order":10002}]
software: []
---

# TrimUI Brick — Per-LED Hardware (NextUI LED'oh)

## Полезные детали

Автор разобрал устройство и проверял LED sysfs через SSH. Сообщает о 14 независимо адресуемых RGB: позиции 1–8 верхняя панель, 9 F2, 10 F1, 11 L1, 12 L2, 13 R2, 14 R1. Интерфейс `/sys/class/led_anim/frame_hex`; readback неполный, справка драйвера о 23 позициях не соответствует его экземпляру.

Критический риск: повторная запись без переключения `effect_enable` блокировала драйвер. Автор применил обход с переключением эффекта между кадрами. Это external report, не гарантированный API. Не выполнять записи из audio callback; отдельный ограниченный по частоте worker, аппаратное тестирование и восстановление прежнего состояния.

## Ограничения

В заголовке отчёта модель указана как tg5040, тогда как отдельное hardware testing исследует TG3040. Не исправлять чужой идентификатор догадкой; сверить ревизию/маркировку и LED mapping собственного Brick. Не переносить позиции на Pro или Hammer автоматически.
