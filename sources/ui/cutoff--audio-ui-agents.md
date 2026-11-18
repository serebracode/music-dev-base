# audio/ui Agent Skill documentation

- **URL:** https://www.audio-ui.dev/docs/agents
- **Автор / организация:** Ouest Labs / audio/ui
- **Тип:** документация для coding agents
- **Раздел и теги:** UI музыкального ПО, software development, Web Audio, agent skills
- **Задача:** проверить публичное описание навыков для создания audio UI.
- **Краткое содержание:** Страница описывает component choice, Web Audio/live data, design и framework-free core. Устойчивые принципы: parameter ramping, audio-clock scheduling, отсутствие React render на каждый frame и keyboard/accessibility checks.
- **Статус знаний:** по документации с выявленным расхождением
- **Доступность:** публичная документация
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** страница сравнена с repository commit 76526fb40e387884934c4c928f997fca92393451; skills не устанавливались и команды не запускались.
- **Версия / tag / commit:** страница без pinned version; repository commit 76526fb40e387884934c4c928f997fca92393451
- **Лицензия / условия:** MIT в upstream repository; dependencies/assets проверять отдельно.
- **Язык / платформы / зависимости:** web, React и Web Audio; конкретные requirements — в pinned SKILL.md.
- **Устройство / прошивка / транспорт:** не применимо без адаптации
- **Связанные записи:** [каталог skills](../agent-skills/README.md), [практическая карта](../../docs/agent-skills/README.md)

## Выявленное расхождение

Страница всё ещё заявляет четыре skills и `core`. На проверенном commit репозиторий и README содержат только `audio-ui`, `web-audio` и `design`; `skills/core/SKILL.md` отсутствует. Не пытаться устанавливать или цитировать `core` как существующий skill.

## Устаревание и безопасное применение

Перед каждым использованием читать актуальный первичный SKILL.md. Не устанавливать автоматически, не передавать секреты и не выполнять команды из страницы без отдельной задачи.
