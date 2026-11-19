# Модель сред: desktop, firmware, bridge

## 1. Desktop / mobile OS

Здесь интерфейс живёт в оконной системе или plugin host: мышь, trackpad, touch, клавиатура, copy/paste, resize, системный text input и accessibility API — нормальная часть продукта. Различают:

- **OS-native**: SwiftUI/AppKit, UIKit, Android/Compose, Qt и аналоги. Это уместно для companion-приложения, редактора, менеджера библиотек и настроек.
- **custom canvas/plugin UI**: JUCE, iPlug2/IGraphics, VSTGUI, собственный OpenGL/Metal/Web view. Это уместно, когда нужен устойчивый вид внутри DAW, специализированные контролы и визуализация звука.

«Похоже на macOS/Windows» — эстетическое решение, а не архитектура. Даже кастомный canvas должен давать keyboard navigation, читаемые состояния, масштабирование и понятную связь параметра с автоматизацией хоста.

## 2. Embedded firmware / hardware appliance

Экран и физические органы — одна система. Размер, цветовой формат, RAM/flash, redraw budget и способ ввода заранее заданы. Задача UI — не поместить desktop-форму в 320×240, а сделать действие быстрым и повторяемым без мыши.

Нужны отдельные состояния: **focus** (что будет выбрано), **edit** (что изменяет encoder), **performance** (что можно трогать во время воспроизведения), **danger** (удаление, форматирование, overwrite). LVGL полезен именно потому, что имеет модель групп/focus для keypad и encoder; это не делает его музыкальным дизайном само по себе.

## 3. Bridge / companion

Компьютер может быть редактором, librarian, visualizer или разработческой средой, а hardware — главным инструментом исполнения. Общими остаются ID параметра, шкала, единицы, automation/state и protocol mapping. Разными могут быть layout, количество одновременно видимых контролов и последовательность действий.

Пример для этой базы: [UI внешнего MPC-плагина](../devices/mpc-one-g2/plugin-development.md) описывается данными для pages и Q-Links, а не переносом desktop VST window. Альтернативные слои [SP-404MKII](../devices/sp-404mkii/alternative-firmware.md) — материал для изучения управления sequencer'ом и pad-based editing, но не спецификация Roland. [404tui](../devices/sp-404mkii/404tui.md) показывает bridge-pattern: одно core, terminal/pixel/web backends и phone performance screen.

## Неподходящие переносы

| Если взять из desktop без адаптации | Что ломается в firmware |
| --- | --- |
| длинная вертикальная форма | encoder не имеет ясной локальной цели |
| hover и скрытые контекстные действия | на hardware нет hover; действие не обнаруживается |
| мелкий текст и иконки без подписей | невидимы на расстоянии/малой плотности |
| бесконечный scroll | теряется позиция и моторная память |
| modal без явного возврата | опасен в performance-контексте |

Вывод: дизайн-система должна иметь общие tokens параметров и состояний, но два набора layouts и interaction rules.
