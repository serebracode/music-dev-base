# elekloader doc-hygiene skill

- **URL:** https://github.com/elekloader/elekloader/blob/f20ffda0a9d3ac008b7285ab01ca4dd8da58341f/.claude/skills/doc-hygiene/SKILL.md
- **Автор / организация:** elekloader contributors
- **Тип:** project workflow skill / первичный источник
- **Раздел и теги:** documentation, AGENTS.md, knowledge architecture, link audit
- **Задача:** изучить практику контроля качества и размера технической документации.
- **Краткое содержание:** Skill распределяет факты по аудитории и единственному каноническому месту, отделяет текущую reference documentation от истории исследования и использует audit script для ссылок, section references и size budgets.
- **Статус знаний:** по первичному SKILL.md
- **Доступность:** публичный источник, проверен 2026-11-18
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** прочитаны SKILL.md, AGENTS.md и repository LICENSE; script не запускался.
- **Версия / tag / commit:** repository commit f20ffda0a9d3ac008b7285ab01ca4dd8da58341f
- **Лицензия / условия:** repository GPL-2.0; reuse текста или script требует GPL-compatible решения и сохранения условий.
- **Язык / платформы / зависимости:** Python audit script, Git и структура elekloader docs
- **Устройство / прошивка / транспорт:** относится к документации проекта, не к firmware runtime
- **Связанные записи:** [каталог skills](README.md), [практическая карта](../../docs/agent-skills/README.md)

## Что переносимо как принцип

Один факт должен иметь одно каноническое место; README и AGENTS не превращаются во вторую wiki; reference описывает текущее состояние, а chronology и investigation logs хранятся отдельно; broken links и рост документации проверяются автоматически.

## Ограничение

Это внутренний skill elekloader. Его paths, budgets и команды нельзя запускать в music-dev-base без отдельной адаптации. В нашу базу переносится анализ подхода, а не GPL script.
