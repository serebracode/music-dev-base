# monome norns UI library

- **URL:** https://monome.org/docs/norns/reference/lib/ui
- **Автор / организация:** monome / contributor @markeats
- **Тип:** официальная API-документация
- **Раздел и теги:** UI музыкального ПО, firmware UI, norns
- **Задача:** изучить минимальный набор primitives для script UI на малом экране.
- **Краткое содержание:** Библиотека `ui` описывает pages, tabs, list/scrolling list, dial, slider, message и playback icon. Документация указывает, что элементы можно комбинировать, а библиотека отвечает за redraw и упрощает query state.
- **Статус знаний:** по документации
- **Доступность:** публичная документация
- **Дата проверки:** 2026-11-17
- **Способ и результат проверки:** прочитана официальная reference page; код и target hardware не запускались.
- **Версия / tag / commit:** не указан
- **Лицензия / условия:** не проверено; не копировать реализацию без отдельной проверки.
- **Язык / платформы / зависимости:** Lua / norns
- **Устройство / прошивка / транспорт:** norns; версия не указана
- **Связанные записи:** [Norns patterns](../../docs/ui/norns-patterns.md), [studies](monome--norns-studies.md)

## Полезные детали

Для собственной design system полезно отделить семантические элементы (page/list/dial/message/playback state) от renderer и физического controller mapping.

## Ограничения и следующий шаг

Не выдавать API за кроссплатформенный standard. При адаптации проверить redraw budget и поведение focus/edit на целевом железе.
