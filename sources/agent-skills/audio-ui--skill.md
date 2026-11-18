# audio-ui skill

- **URL:** https://github.com/ouestlabs/audio-ui/blob/76526fb40e387884934c4c928f997fca92393451/skills/audio-ui/SKILL.md
- **Автор / организация:** Ouest Labs / audio/ui
- **Тип:** AI agent skill / первичный источник
- **Раздел и теги:** software development, UI, accessibility, components
- **Задача:** сохранить проверяемую инструкцию агента для разработки ПО или интерфейса.
- **Краткое содержание:** Выбор и установка audio/ui components, value/event contracts, styling, accessibility и управление агентом.
- **Статус знаний:** по первичному SKILL.md
- **Доступность:** публичный источник, проверен 2026-11-18
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** прочитан исходный SKILL.md; команды не выполнялись, skill не устанавливался.
- **Версия / tag / commit:** v1.3.0; repository commit 76526fb40e387884934c4c928f997fca92393451
- **Лицензия / условия:** MIT по repository LICENSE.
- **Язык / платформы / зависимости:** сверять в pinned source и целевом проекте
- **Устройство / прошивка / транспорт:** не доказывает совместимость с устройством; требуется отдельный тест
- **Связанные записи:** [каталог skills](README.md), [практическая карта](../../docs/agent-skills/README.md)

## Полезные детали

Отделяет UI-компоненты от Web Audio runtime. Для real-time audio и live data направляет к web-audio skill. Требует keyboard access и accessible names.

## Устаревание и безопасное применение

Сверять названия компонентов и install commands с текущим registry. Не считать skill документацией API.
