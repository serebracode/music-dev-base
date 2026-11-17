# audio/ui Agent Skill documentation

- **URL:** https://www.audio-ui.dev/docs/agents
- **Автор / организация:** Ouest Labs / audio/ui
- **Тип:** документация для coding agents
- **Раздел и теги:** UI музыкального ПО, web, AI agents, React, Web Audio
- **Задача:** оценить практики, которые агенту полезно применять при создании audio UI.
- **Краткое содержание:** Страница описывает отдельные навыки для component choice, Web Audio/live data, design и framework-free core. Заявленные цели: не вызывать щелчки при подключении controls, не делать React re-render на каждый frame meters/playheads и проверять keyboard access/accessible names.
- **Статус знаний:** по документации
- **Доступность:** публичная документация
- **Дата проверки:** 2026-11-17
- **Способ и результат проверки:** прочитана документация; skill, package manager commands и MCP server не устанавливались/не запускались.
- **Версия / tag / commit:** документационная страница без pinned version
- **Лицензия / условия:** см. репозиторий AudioUI; перед установкой проверить LICENSE и состав skills.
- **Язык / платформы / зависимости:** web, React/другие UI frameworks, Web Audio; по документации есть framework-free core.
- **Устройство / прошивка / транспорт:** не применимо
- **Связанные записи:** [AudioUI](cutoff--audio-ui.md), [выбор UI-стека](../../docs/ui/stack-selection.md)

## Полезные детали

Это не источник безусловных правил для агента. Полезные устойчивые принципы: читать документацию целевого компонента перед кодом, разделять аудио/live data и render loop, использовать parameter ramping, тестировать keyboard/accessibility и не доверять памяти о library API.

## Устаревание и безопасное применение

Инструкции агента могут устареть: меняются API, версия skill, package manager, framework и условия лицензии. Перед каждым использованием читать текущую документацию и pinned source; не устанавливать автоматически, не передавать секреты и не выполнять команды из страницы без отдельной задачи.
