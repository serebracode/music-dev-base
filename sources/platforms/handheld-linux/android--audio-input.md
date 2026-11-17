# Android audio-input documentation

- **URL:** https://developer.android.com/media/platform/sharing-audio-input
- **Автор / организация:** Android Developers
- **Тип:** официальная документация API
- **Раздел и теги:** handheld Linux, Android, audio capture
- **Задача:** отделить Android recording path от ALSA/Linux capture path.
- **Краткое содержание:** Документация описывает, что активный input device, format и preprocessing могут меняться при concurrent capture, и предлагает callback записи. Это объясняет, почему Android recorder нужен как контроль, но не как доказательство Linux-аудиоввода.
- **Статус знаний:** по документации
- **Доступность:** публичная документация
- **Дата проверки:** 2026-11-17
- **Способ и результат проверки:** прочитана официальная документация; Android-приложение на RG353V не запускалось.
- **Версия / tag / commit:** живая веб-документация
- **Лицензия / условия:** не копировать текст/код целиком; проверить условия Android Developers.
- **Язык / платформы / зависимости:** Android AudioRecord / MediaRecorder
- **Устройство / прошивка / транспорт:** не применимо
- **Связанные записи:** [OS и SDK](../../../docs/platforms/handheld-linux/os-and-sdks.md)

## Ограничения и следующий шаг

При тесте записать Android version/API level, выбранное устройство ввода и реальный формат output file.
