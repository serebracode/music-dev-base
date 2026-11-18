# M8Tape

- **URL:** https://github.com/romainguerif/M8Tape
- **Автор / организация:** Romain Guerif
- **Тип:** репозиторий / recorder prototype
- **Раздел и теги:** TrimUI Brick, USB Audio, multichannel recording
- **Задача:** Изучить 24-channel USB capture, storage pipeline и device detection.
- **Краткое содержание:** README на commit 1b9a0749f2826bad3c465ef5943880bb20a32354 описывает 24ch S24_3LE/44.1 kHz capture, splitting, USB tuning и RAM fallback. Автор прямо пишет, что реальный arecord capture на Brick ещё не подтверждён.
- **Статус знаний:** по документации
- **Доступность:** публичный источник; доступность проверена 2026-11-18 либо подтверждена GitHub connector
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** первичный URL/README/issue просмотрен; код не запускался, устройство не тестировалось
- **Версия / tag / commit:** commit 1b9a0749f2826bad3c465ef5943880bb20a32354
- **Лицензия / условия:** LICENSE в корне не найден 2026-11-18
- **Язык / платформы / зависимости:** см. источник; фиксировать exact target перед сборкой
- **Устройство / прошивка / транспорт:** только явно названные в источнике
- **Связанные записи:** [каталог](README.md), [рабочая база TrimUI](../../../docs/platforms/handheld-linux/trimui-brick-development.md)

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Pipeline simulation не равна device verification.
