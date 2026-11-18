# vcv-panel skill

- **URL:** https://github.com/gabriel-roth/vcv-panel-gen/blob/1d6632d8812dcb8cf996325ed182ed2f93553ece/skills/vcv-panel/SKILL.md
- **Автор / организация:** Gabriel Roth / vcv-panel-gen
- **Тип:** AI agent skill / первичный источник
- **Раздел и теги:** interface design, VCV Rack, MetaModule, SVG, tooling
- **Задача:** сохранить проверяемую инструкцию агента для разработки ПО или интерфейса.
- **Краткое содержание:** Создание и изменение panel SVG из декларативного spec с validation и browser preview.
- **Статус знаний:** по первичному SKILL.md
- **Доступность:** публичный источник, проверен 2026-11-18
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** прочитан исходный SKILL.md; команды не выполнялись, skill не устанавливался.
- **Версия / tag / commit:** repository commit 1d6632d8812dcb8cf996325ed182ed2f93553ece
- **Лицензия / условия:** MIT для vcv-panel-gen; VCV preview assets и сторонняя графика имеют отдельные условия.
- **Язык / платформы / зависимости:** сверять в pinned source и целевом проекте
- **Устройство / прошивка / транспорт:** не доказывает совместимость с устройством; требуется отдельный тест
- **Связанные записи:** [каталог skills](README.md), [практическая карта](../../docs/agent-skills/README.md)

## Полезные детали

Требует сначала извлечь реальные controls из module code, рассчитать layout, хранить spec рядом с модулем, запускать check и оценивать panel через preview. Generated SVG не предлагается править вручную.

## Устаревание и безопасное применение

Не разрешать skill придумывать controls. Persistent theme preferences менять только осознанно; перед reuse проверить VCV graphics restrictions.
