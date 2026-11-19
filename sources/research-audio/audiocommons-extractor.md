# Audio Commons Audio Extractor

- **URL:** https://audiocommons.github.io/2018/07/15/audio-commons-audio-extractor.html
- **Автор / организация:** Audio Commons / Frederic Font
- **Тип:** техническая документация
- **Раздел и теги:** research, audio descriptors, feature extraction, metadata
- **Задача:** Получить пример схемы машинно извлекаемых признаков аудио.
- **Краткое содержание:** Audio Extractor объединяет анализ музыкальных и немузыкальных звуков и выдаёт metadata, tonal, rhythmic и timbral features. Страница показывает конкретный JSON output, включая loudness, temporal centroid и log attack time.
- **Статус знаний:** по документации
- **Доступность:** доступен
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** Открыта официальная страница Audio Commons от 15 июля 2018 года; сверены назначение и пример полей.
- **Версия / tag / commit:** публикация 2018; состояние реализации требует новой проверки
- **Лицензия / условия:** условия кода и моделей на этой странице не установлены; reference до отдельного аудита репозитория
- **Язык / платформы / зависимости:** английский; пакет анализа аудио
- **Устройство / прошивка / транспорт:** не применимо
- **Связанные записи:** [Peeters et al.](peeters-2011-timbre-toolbox.md), [Timbre Toolbox](timbre-toolbox-r2021a.md)

## Полезные детали

Полезен как пример версионируемого feature schema. В собственной базе рядом с числом должны храниться algorithm/version, units, windowing и aggregation.

## Ограничения и следующий шаг

Страница прямо называет инструменты work in progress в 2018 году; не считать её текущим production recommendation.
