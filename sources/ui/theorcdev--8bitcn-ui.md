---
id: "source-ui-theorcdev-8bitcn-ui"
title: "TheOrcDev/8bitcn-ui"
url: "https://github.com/TheOrcDev/8bitcn-ui"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-18"
version: "current upstream repository; 8bitcn/ui v2 documentation reviewed"
commit: null
verification_ref: "Official site, documentation, README and MIT license reviewed 2026-12-18"
license: "MIT"
license_status: "verified"
license_notes: "Repository is MIT. Verify component dependencies, registry payloads and Press Start 2P font terms separately; do not assume the website license covers third-party assets."
reuse: "A"
devices: ["trimui-brick"]
topics: ["ui","web-ui","retro-ui","design-system","components","accessibility","trimui-adaptation","ai-agents"]
monitor: [{"id":"github:TheOrcDev/8bitcn-ui","name":"GitHub: TheOrcDev/8bitcn-ui","kind":"github","repo":"TheOrcDev/8bitcn-ui","files":["README.md","license.md","components","registry.json"],"order":18},{"id":"http:8bitcn","name":"8bitcn/ui documentation","kind":"http","url":"https://www.8bitcn.com/docs","order":1}]
software: [{"group":"desktop-ui","order":18,"name":"8bitcn/ui","role_ru":"MIT-библиотека ретро-компонентов для React/shadcn и reference для малых экранов","role_en":"MIT retro component library for React/shadcn and a reference for small-screen UI","summary_ru":"Copy-paste компоненты и blocks: pixel typography, buttons, panels, tabs, sliders, charts, bars, menus и agent guide. Код рассчитан на web/React; для TrimUI переносится как визуальная грамматика и отдельная native-реализация, не как React runtime.","summary_en":"Copy-paste components and blocks: pixel typography, buttons, panels, tabs, sliders, charts, bars, menus and an agent guide. The code targets web/React; for TrimUI, port the visual grammar into a native implementation rather than shipping the React runtime.","platform_ru":"Web/React/shadcn; адаптация возможна для SDL/LVGL/другого native UI на TrimUI","platform_en":"Web/React/shadcn; adaptable to SDL/LVGL/another native UI layer on TrimUI","reuse":"A","preview":{"status":"verified-external","source_url":"https://www.8bitcn.com/","image_url":"https://raw.githubusercontent.com/TheOrcDev/8bitcn-ui/main/public/og.png","alt_ru":"Ретро-компоненты 8bitcn/ui","alt_en":"8bitcn/ui retro components","rights":"External source preview only; not stored in this repository."}}]
---

# TheOrcDev/8bitcn-ui

## Что это

8bitcn/ui — MIT-библиотека ретро-компонентов и blocks для React/shadcn. Документация перечисляет buttons, panels, tabs, sliders, charts, health/XP bars, menus, dialogs и другие элементы; есть registry и отдельный guide для coding agents.

## Польза для music-dev-base

Источник полезен не только как «пиксельный стиль», а как набор наблюдаемых правил:

- крупная пиксельная типографика и явная иерархия;
- прямоугольные состояния вместо абстрактных pill-бейджей;
- progress/health/XP bars как компактное отображение непрерывного параметра;
- command/menu patterns, keyboard focus и доступные состояния;
- blocks как композиционные примеры для dashboard и tool panels.

## Адаптация для TrimUI Brick

Переносить нужно не React-код, а семантику и геометрию:

1. выбрать целевой renderer: SDL, LVGL или существующий native UI;
2. заменить DOM/shadcn primitives на fixed-size draw calls, focusable controls и encoder/button navigation;
3. сократить количество одновременно видимых элементов, сохранить selected/focus/disabled различия без hover;
4. заменить web font на локально разрешённый bitmap/vector font с проверенным license;
5. измерить memory, redraw cost, input latency и читаемость на реальном экране.

MIT допускает собственную native-реализацию, но лицензии зависимостей, registry payloads и Press Start 2P проверяются отдельно. Не переносить Tailwind, React runtime или web accessibility assumptions на устройство автоматически.

## Статус

"web-native": прямой донор для web/desktop UI; "adaptation-candidate": источник визуальных и interaction patterns для TrimUI Brick. Не является подтверждением наличия на Brick SDL/LVGL, GPU или конкретного шрифта.
