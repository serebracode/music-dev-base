# dn2_firmware_explore agent workflow

- **URL:** https://github.com/angellinares/dn2_firmware_explore/blob/0394bbd627e40c8beb6a39e2ff368dad81d9afc0/AGENTS.md
- **Автор / организация:** angellinares/dn2_firmware_explore
- **Тип:** project-specific agent instructions; не устанавливаемый skill
- **Раздел и теги:** firmware development, agents, testing, hardware safety
- **Задача:** ограничить действия coding agent при работе с firmware research.
- **Краткое содержание:** следовать CONTRIBUTING, не push в main, запускать fast tests перед PR и никогда не flash instrument.
- **Статус знаний:** первичный AGENTS.md
- **Доступность:** stable permalink, проверен 2026-11-19
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** прочитаны AGENTS.md и CONTRIBUTING.md; команды не выполнялись.
- **Версия / commit:** `0394bbd627e40c8beb6a39e2ff368dad81d9afc0`
- **Лицензия / условия:** repository AGPL-3.0-or-later
- **Связанные записи:** [каталог agent skills](README.md), [firmware development](../../docs/devices/digitone-ii/firmware-development.md)

## Почему полезно

Это хороший safety pattern для hardware projects: агент готовит code, tests и PR, но физическое flashing и hardware validation остаются у владельца устройства.

## Ограничение

Формального `SKILL.md` в upstream tree не найдено. Не называть эту запись устанавливаемым skill и не переносить repository-specific commands без адаптации.
