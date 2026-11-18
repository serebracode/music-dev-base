# trimui-fixes: NextUI USB DAC routing

- **URL:** https://github.com/jaezdev/trimui-fixes
- **Автор / организация:** jaezdev
- **Тип:** репозиторий / workaround
- **Раздел и теги:** TrimUI Brick, NextUI, ALSA, SDL, USB DAC
- **Задача:** Изучить явный выбор USB playback device.
- **Краткое содержание:** На единственном commit fa01c71ce99f26c0a861bd45ce76fc216b742bd9 автор сообщает, что bundled libasound игнорирует asoundrc/asound.conf, и выбирает USB card через AUDIODEV. Hotplug требует restart.
- **Статус знаний:** по документации
- **Доступность:** публичный источник; доступность проверена 2026-11-18 либо подтверждена GitHub connector
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** первичный URL/README/issue просмотрен; код не запускался, устройство не тестировалось
- **Версия / tag / commit:** commit fa01c71ce99f26c0a861bd45ce76fc216b742bd9
- **Лицензия / условия:** LICENSE в корне не найден 2026-11-18; не копировать реализацию без разрешения
- **Язык / платформы / зависимости:** см. источник; фиксировать exact target перед сборкой
- **Устройство / прошивка / транспорт:** только явно названные в источнике
- **Связанные записи:** [каталог](README.md), [рабочая база TrimUI](../../../docs/platforms/handheld-linux/trimui-brick-development.md)

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Нужна независимая проверка exact NextUI build и DAC; card-id selection должен исключать MIDI-only/capture-only devices.
