# GrainBrick README

- **URL:** https://github.com/ETRNLIAM/GrainBrick/blob/main/README.md
- **Автор / организация:** ETRNLIAM
- **Тип:** README проекта
- **Раздел и теги:** handheld Linux, KNULLI, granular synthesis, live audio, MIDI
- **Задача:** фиксировать текущую область приложения, подтверждённые цели и границы переносимости.
- **Краткое содержание:** GrainBrick Beta 2.0 — экспериментальный granular sound instrument для Linux-based handheld consoles. README перечисляет LIVE MODE, RHYTHM, расширенный ORBIX, wavetable oscillators, tempo и MIDI; tested devices — Original TrimUI Brick и Anbernic RG40XXV на KNULLI.
- **Статус знаний:** по документации
- **Доступность:** публичный источник
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** README и метаданные репозитория прочитаны через GitHub; код, release asset, firmware и команды не запускались.
- **Версия / tag / commit:** README указывает current release Beta 2.0; точный проверенный релиз вынесен в [отдельную карточку](grainbrick--2.0-release.md).
- **Лицензия / условия:** приложение бесплатно для скачивания, но его original application code сейчас не лицензирован как open source; bundled third-party notices и required source materials находятся в release ZIP.
- **Язык / платформы / зависимости:** Linux handheld consoles; подтверждены Original TrimUI Brick + KNULLI и Anbernic RG40XXV + KNULLI; hardware-specific USB audio и BLE MIDI зависят от ОС и периферии.
- **Устройство / прошивка / транспорт:** KNULLI; другие handheld могут работать, но exact Beta 2.0 на них не валидирована.
- **Связанные записи:** [релиз 2.0](grainbrick--2.0-release.md), [каталог handheld-источников](README.md), [примеры по платформам](../../../docs/software-examples/README.md)

## Полезные детали

Beta 2.0 устанавливается отдельно от Beta 1.0.1. Перед удалением старой версии README требует сохранить пользовательские projects, samples, recordings и settings. Для установки нужен прикреплённый release ZIP, а не автоматически созданный GitHub source archive.

## Ограничения и следующий шаг

Не считать заявленную совместимость переносимой на RG353V или другую модель. Для новой цели отдельно проверить OS build, architecture/ABI, input mapping, display, audio input/output, latency, MIDI и сохранение данных. Не копировать закрытый код, binary или assets без разрешения.
