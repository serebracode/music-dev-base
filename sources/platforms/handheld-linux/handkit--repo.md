# Handkit

- **URL:** https://github.com/code-beans/handkit
- **Автор / организация:** code-beans
- **Тип:** репозиторий / SDK
- **Раздел и теги:** handheld Linux, SDL3, toolchain, packaging
- **Задача:** Собрать и доставить нативное приложение на Linux-handheld с macOS или Linux.
- **Краткое содержание:** Pinned Zig/Clang toolchain, SDL3 backend, helper library и packaging. На commit 75d0e6825005f86356afb581b178b69d17173098 Brick Pro/NextUI и dArkOSRE/R36S отмечены как tested; обычный Brick — not yet tested.
- **Статус знаний:** по документации
- **Доступность:** публичный источник; доступность проверена 2026-11-18 либо подтверждена GitHub connector
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** первичный URL/README/issue просмотрен; код не запускался, устройство не тестировалось
- **Версия / tag / commit:** commit 75d0e6825005f86356afb581b178b69d17173098
- **Лицензия / условия:** MIT: https://github.com/code-beans/handkit/blob/75d0e6825005f86356afb581b178b69d17173098/LICENSE
- **Язык / платформы / зависимости:** см. источник; фиксировать exact target перед сборкой
- **Устройство / прошивка / транспорт:** только явно названные в источнике
- **Связанные записи:** [каталог](README.md), [рабочая база TrimUI](../../../docs/platforms/handheld-linux/trimui-brick-development.md)

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Код не запускался; поддержка audio — SDL3, не специализированный low-latency engine.
