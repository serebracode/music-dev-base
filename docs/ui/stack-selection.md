# Выбор UI-стека

| Контекст | Подходящие источники | Когда выбирать | Важная оговорка |
| --- | --- | --- | --- |
| C++ VST/AU/AAX/LV2 plugin или desktop app | JUCE, iPlug2, VSTGUI | общий C++ codebase, host integration, audio-centric controls | проверить коммерческие условия и формат плагина отдельно |
| Apple app на SwiftUI | AudioKitUI, AudioKit Controls | iOS/macOS и готовые SwiftUI sound controls | это не кроссплатформенный plugin UI |
| MCU / fixed display | LVGL, Qt for MCUs | firmware с заданным display/input/памятью | библиотека не заменяет карту физических контролов |
| инженерный tool / debug screen | Dear ImGui, Nuklear | редактор параметров, internal tools, быстрый prototype | не автоматически финальный музыкальный UX |
| web instrument / web plugin | audio/ui, webaudio-controls, WAM | browser, React/Web Components, modular Web Audio host | проверить bundle size, accessibility и лицензию |
| графическая отправная точка | UI Mother, Medialoot и подобные | moodboard/visual prototype | ассеты не являются системой взаимодействия; лицензию проверять до использования |

## Быстрое решение

- Нужны VST/AU/AAX и единый C++ продукт → начать с JUCE/iPlug2/VSTGUI после проверки лицензии.
- Нужен экран прибора и encoders/buttons → сначала описать control grammar и ограничение железа; затем рассмотреть LVGL/Qt for MCUs.
- Нужен браузерный контроллер или web-DAW → решить, нужен ли стандарт WAM; для UI сравнить audio/ui и webaudio-controls.
- Нужен UI только для настройки DSP во время разработки → Dear ImGui/Nuklear могут ускорить работу, но не доказывают пригодность для конечного продукта.

Ни один из вариантов не означает «лучший вообще». Выбор фиксируется в ADR с target OS/device, input model, API/host, лицензией, CPU/RAM/display budget и требованиями доступности.
