---
id: "source-ui-opengamehq-game-ui-database"
title: "OpenGame Game UI Database"
url: "https://opengame.io/gui"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-23"
version: "catalogue reviewed 2026-12-23"
commit: null
verification_ref: "OpenGame GUI page, GitHub repository and public API documentation reviewed 2026-12-23"
license: "MIT"
license_status: "verified"
license_notes: "Repository code is MIT. The database contains third-party game-inspired interface material; treat images and videos as reference material, not automatically reusable assets."
reuse: "C"
devices: ["trimui-brick"]
topics: ["ui","visual-reference","game-ui","screen-layout","hud","pixel-art","ai-agents","trimui-adaptation"]
monitor: [{"id":"github:opengamehq/game-ui-database","name":"GitHub: opengamehq/game-ui-database","kind":"github","repo":"opengamehq/game-ui-database","files":["README.md","LICENSE.md","docs","data"] ,"order":19},{"id":"http:opengame-gui","name":"OpenGame GUI database and API","kind":"http","url":"https://opengame.io/gui","order":19}]
software: [{"group":"desktop-ui","order":19,"name":"OpenGame Game UI Database","role_ru":"Машиночитаемая база экранов и видеопримеров интерфейсов для поиска UI-паттернов","role_en":"Machine-readable database of interface screens and gameplay clips for UI pattern research","summary_ru":"15 112 экранов в 1 574 полных наборах, 29 типов экранов, фильтры по стилю, жанру, платформе и эпохе; есть MCP-сервер, CLI и read-only API. Полезно для анализа HUD, меню, инвентаря, карт и экранных композиций музыкального ПО.","summary_en":"15,112 screens in 1,574 complete sets, 29 screen types, and filters by style, genre, platform and era; includes an MCP server, CLI and read-only API. Useful for studying HUDs, menus, inventories, maps and screen compositions for music software.","platform_ru":"Web/API/MCP; адаптация паттернов возможна для SDL/LVGL/native UI на TrimUI","platform_en":"Web/API/MCP; patterns can be adapted to SDL/LVGL/native UI on TrimUI","reuse":"C","preview":{"status":"verified-external","source_url":"https://opengame.io/gui","image_url":"https://opengame.io/gui","alt_ru":"OpenGame Game UI Database","alt_en":"OpenGame Game UI Database","rights":"Use as an external reference preview; do not copy third-party game screenshots into the repository without checking rights."}}]
---

# OpenGame Game UI Database

## Что это

OpenGame — открытая база экранов игровых интерфейсов и коротких gameplay-видео для людей и coding agents. Репозиторий заявляет 15 112 экранов в 1 574 полных наборах; каждый набор моделирует целостную систему интерфейса: title screen, menu, HUD, inventory, map, settings и другие экраны.

## Что полезно для музыкального ПО

- таксономия из 29 типов экранов помогает проектировать карту интерфейса;
- можно искать не только по игре, но и по типу экрана, стилю, жанру, платформе и эпохе;
- полные наборы показывают согласованность одной визуальной системы;
- API и MCP позволяют агенту получать конкретные экраны и наборы, а не пересказывать страницу;
- видео полезны для анализа переходов, состояния элементов и плотности информации.

## Адаптация для TrimUI

OpenGame не является библиотекой готовых компонентов для TrimUI. Использовать нужно паттерны: иерархию экранов, HUD, меню, фокус, состояния и композицию. Для Brick следует отдельно пересобрать их под маленькое разрешение, кнопочную навигацию, отсутствие hover, ограниченную память и SDL/LVGL/native renderer. Не переносить игровые изображения как ассеты без проверки прав.

## Доступ для агентов

Публичный MCP: `https://gui.opengame.io/mcp`. Read-only API: `https://gui.opengame.io/v1/search`, `/v1/sets`, `/v1/types`; CLI опубликован в репозитории. Источник можно подключать агенту для поиска визуальных референсов по типу экрана и стилю.
