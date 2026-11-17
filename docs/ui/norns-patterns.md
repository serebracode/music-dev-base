# Norns: изучаемые interaction patterns

Norns — ценный референс не потому, что его Lua API надо буквально переносить в другой продукт, а потому что он связывает маленький экран, keys/encoders, pages и музыкальные задачи в короткую модель взаимодействия.

## Что подтверждает документация

Официальная библиотека `ui` даёт готовые элементы: pages, tabs, lists и scrolling lists, dials/sliders, messages и playback icon. Она берёт redraw на себя и позволяет состоянию UI структурировать script. Учебные материалы norns отдельно показывают работу с keys/encoders, screen drawing, parameters, clock, MIDI/OSC и file storage.

## Что переносить как принцип

- **Малое число ясных примитивов.** Page, tab, list, dial и temporary message покрывают много музыкальных задач без копирования desktop layout.
- **Состояние и redraw разделены.** UI читает состояние, а audio/clock не должны зависеть от отрисовки кадра.
- **Физический контроллер — первичен.** Сначала назначение keys/encoders и visual feedback, затем виджет.
- **Прогрессивная сложность.** Intro studies переходят от input и screen к parameters/time, затем к MIDI, clock, OSC и engine.
- **Изучаемые маленькие примеры.** Для приборов и live-инструментов полезнее короткие сквозные сценарии, чем один большой абстрактный UI kit.

## Чего не следует переносить автоматически

API norns, его экранная геометрия и Lua model — свойства конкретной платформы. Любой новый прибор должен заново проверить свой display, количество контролов, latency/audio architecture, доступность, storage и режимы ошибок.

Источники: [norns studies](../../sources/ui/monome--norns-studies.md), [norns UI library](../../sources/ui/monome--norns-ui.md).
