# NextUI #891: MIDI-only controller misdetected as DAC

- **URL:** https://github.com/LoveRetro/NextUI/issues/891
- **Автор / организация:** LoveRetro / reporter
- **Тип:** issue / hardware investigation
- **Раздел и теги:** NextUI, ALSA, USB MIDI, USB Audio
- **Задача:** Не допустить разрушения playback route при подключении MIDI-only устройства.
- **Краткое содержание:** Issue содержит ALSA/sysfs evidence для Novation Launch Control XL 3: control и MIDI nodes есть, PCM playback/capture нет, но NextUI записывает card как default DAC.
- **Статус знаний:** внешний технический отчёт
- **Доступность:** публичный источник; доступность проверена 2026-11-18 либо подтверждена GitHub connector
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** первичный URL/README/issue просмотрен; код не запускался, устройство не тестировалось
- **Версия / tag / commit:** NextUI 20261013-0, commit 39a06de; issue проверен 2026-11-18
- **Лицензия / условия:** Условия репозитория NextUI проверять отдельно; issue используется как технический отчёт
- **Язык / платформы / зависимости:** см. источник; фиксировать exact target перед сборкой
- **Устройство / прошивка / транспорт:** только явно названные в источнике
- **Связанные записи:** [каталог](README.md), [рабочая база TrimUI](../../../docs/platforms/handheld-linux/trimui-brick-development.md)

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Фикс в базе не подтверждён; нужен повторный тест после upstream изменений.
