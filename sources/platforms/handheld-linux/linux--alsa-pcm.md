# Linux ALSA PCM documentation

- **URL:** https://docs.kernel.org/sound/kernel-api/writing-an-alsa-driver.html
- **Автор / организация:** Linux kernel documentation
- **Тип:** официальная документация
- **Раздел и теги:** handheld Linux, ALSA, PCM, capture
- **Задача:** зафиксировать общий слой PCM/capture отдельно от device-specific driver.
- **Краткое содержание:** ALSA PCM model различает playback и capture streams/substreams. Она не описывает фактическую карту RG353V, её mixer route или поддержку форматов.
- **Статус знаний:** по документации
- **Доступность:** публичная документация
- **Дата проверки:** 2026-11-17
- **Способ и результат проверки:** прочитана официальная документация; driver не собирался.
- **Версия / tag / commit:** живая веб-документация
- **Лицензия / условия:** проверить условия документации перед копированием.
- **Язык / платформы / зависимости:** Linux kernel / ALSA
- **Устройство / прошивка / транспорт:** не применимо
- **Связанные записи:** [audio and firmware](../../../docs/platforms/handheld-linux/audio-and-firmware.md)

## Ограничения и следующий шаг

Сопоставлять общую модель ALSA с выводом `arecord -l/-L` на конкретной системе, а не с именами из чужого образа.
