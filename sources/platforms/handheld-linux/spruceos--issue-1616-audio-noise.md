# spruceOS #1616: Brick Pro idle speaker noise

- **URL:** https://github.com/spruceUI/spruceOS/issues/1616
- **Автор / организация:** spruceUI / reporter
- **Тип:** issue / ALSA mixer investigation
- **Раздел и теги:** Brick Pro, spruceOS, SUNXI-CODEC, speaker amp
- **Задача:** Понять idle noise и подтверждённые mixer controls.
- **Краткое содержание:** Для spruceOS 4.3.4 и nightly report связывает шум с HpSpeaker Switch; A/B через amixer выключает/возвращает шум. Указаны SUNXI-CODEC и playback S16_LE/48 kHz/stereo.
- **Статус знаний:** внешний технический отчёт
- **Доступность:** публичный источник; доступность проверена 2026-11-18 либо подтверждена GitHub connector
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** первичный URL/README/issue просмотрен; код не запускался, устройство не тестировалось
- **Версия / tag / commit:** issue проверен 2026-11-18
- **Лицензия / условия:** issue как отчёт; лицензию кода spruceOS проверять отдельно
- **Язык / платформы / зависимости:** см. источник; фиксировать exact target перед сборкой
- **Устройство / прошивка / транспорт:** только явно названные в источнике
- **Связанные записи:** [каталог](README.md), [рабочая база TrimUI](../../../docs/platforms/handheld-linux/trimui-brick-development.md)

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

numid и control names нельзя переносить на другой image без enumerate/verify.
