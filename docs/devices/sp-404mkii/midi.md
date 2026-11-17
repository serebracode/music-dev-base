# MIDI и управление SP-404MKII

Источник для подтверждённых возможностей — [Roland MIDI Implementation Chart, Version 5](https://static.roland.com/manuals/sp-404mk2_reference_v500/en-US/8010996378593163.html). Этот конспект не заменяет таблицу производителя.

## Режимы нот

| Режим | Назначение |
| --- | --- |
| MIDI Mode A | Банки A–J распределены по каналам 1–10; drum pads используют диапазон B1–E3. |
| MIDI Mode B | Ноты C-1/C0–G6 распределяются иначе; сверять map manual для установленной версии. |
| Channel 16 | chromatic mode использует отдельный note range. |
| Channel 11 | отдельные ноты принимаются для vocoder. |

Velocity принимается и передаётся; Note Off в chart не обозначен как рабочая команда. Не строить logic на release velocity без аппаратной проверки.

## CC и Program Change

Chart документирует CC 16–19, 80–83 и часть служебных CC, включая volume, crossfader и controls для effect buses. Канал выбирает bus/контекст, поэтому один номер CC сам по себе не является полным адресом. Program Change выбирает pattern в сочетании с каналом/банком. Сначала проверять messages через MIDI monitor, с низкой скоростью и на копии проекта.

## Синхронизация

Clock и transport-команды присутствуют в таблице с различающимися признаками Tx/Rx. Song Position и SysEx помечены как unsupported. Не делать из этого вывод о невозможности всего USB control: только о том, что это не опубликованный MIDI SysEx контракт.

## Минимальный тест-план

1. Зафиксировать firmware, MIDI mode и routing.
2. Отправить один Note On, проверить pad и velocity.
3. Проверить один CC для нужного bus, затем минимум/середину/максимум.
4. Проверить Program Change на пустом тестовом pattern.
5. Проверить external clock и transport отдельно.
6. Сохранить capture, настройки и результат.
