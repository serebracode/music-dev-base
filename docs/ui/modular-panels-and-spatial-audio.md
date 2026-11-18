# Модульные панели и пространственное аудио

Обновлено: 2026-11-18. Раздел связывает интерфейсную грамматику VCV Rack, генераторы панелей и практический Ambisonics-проект SP4T. Код, SVG и шрифты в базу не скопированы: сохранены проверенные выводы, версии, лицензии и первичные ссылки.

## Почему это отдельный класс интерфейсов

Модульный rack UI — desktop-интерфейс с метафорой физического прибора. Его основные сущности:

- panel с фиксированной геометрией;
- knobs, switches, buttons, lights и displays;
- отдельно различимые inputs и outputs;
- signal/CV jacks и patch cables;
- компактные labels, grouping и повторяемая сетка;
- видимое состояние соединений и возможность проследить signal flow.

Эту грамматику нельзя напрямую переносить на маленький firmware display. Для устройства полезны семантика, группировка и различимость состояний; patch cables, плотность и физическая панель требуют другой навигации, focus/edit model и pagination.

## SP4T: Ambisonics как модульный signal graph

Nun4tak SP4T 2.0.4 — VCV Rack plugin из 13 модулей. Он использует ambiX: ACN channel ordering и SN3D normalization. Поле передаётся по polyphonic cables:

| Order | Channels |
| --- | ---: |
| first | 4 |
| second | 9 |
| third | 16 |

Группы модулей:

- encoders: Stereo In, Source4 In;
- decoders: Stereo Out, Ears Out;
- processors: Rotate, Flip, Blur Sharp;
- utilities: Gain, Mute, Split, Merge, Split Insert, Smear.

Это полезный пример того, как скрыть многоканальную математику за модульными операциями, сохранив patchable workflow. Однако стандартный Ambisonics описывает направление sound field, а не полноценную дистанцию до источника; spatial resolution ограничена order.

Большая часть DSP SP4T опирается на Spatial Audio Framework. Поэтому SP4T следует изучать как VCV integration/UI layer, а SAF — как основной алгоритмический donor.

## Spatial Audio Framework

SAF — C/C++ framework для Ambisonics, spherical arrays, VBAP, HRIR/HRTF, room simulation, convolution и visualization.

Лицензирование модульное:

- core modules и sofa reader — ISC/permissive;
- optional tracker и HADES — GPLv2;
- third-party code и performance libraries имеют собственные условия.

Для коммерческого или закрытого приложения выбирать только необходимые ISC modules, фиксировать file headers и отдельно проверять BLAS/LAPACK, FFT, SOFA/netCDF и performance dependencies. Не включать GPL optional modules случайно через build flags.

## VCV panel grammar

Официальный panel guide задаёт полезные инженерные правила:

- размеры в mm; 3U height 128.5 mm, width — multiple of 5.08 mm/HP;
- labels должны кратко описывать функцию;
- controls и ports должны иметь достаточный physical spacing;
- outputs визуально отличаются от inputs;
- текст перед сборкой переводится в vector paths;
- component placeholders живут в отдельном hidden layer;
- тип placeholders кодируется цветом: param, input, output, light, custom widget;
- generated C++ привязывает координаты графики к реальным controls.

Это не просто стиль: panel SVG становится источником layout data и build artifact.

## Компоненты VCV и лицензии

VCV Rack code — GPLv3-or-later с Non-Commercial Plugin License Exception и отдельной commercial option.

Графика лицензируется отдельно:

- Component Library graphics — CC BY-NC 4.0;
- visual design Core modules — CC BY-NC-ND 4.0;
- VCV logo/icon нельзя использовать в derivatives;
- коммерческое использование Component Library допускается только в рамках условий VCV Library или отдельной commercial licence.

Следствие: использовать Component Library как референс и preview допустимо только в пределах её условий. Для собственной коммерческой дизайн-системы безопаснее создать оригинальные assets с собственной лицензией.

## Инструменты

| Инструмент | Назначение | Лицензия / граница |
| --- | --- | --- |
| vcv-panel-gen | spec-driven SVG, hidden component layer, text-to-path, validation, browser preview, MetaModule sync | MIT code; preview может использовать VCV art с отдельными CC/commercial terms |
| Eurorack Panel Designer | physical panels, parts, holes, SVG/PNG/KiCad/STL, 2D/3D preview | MIT code; проверить bundled fonts, UI kit и assets отдельно |
| Faceplate | visual WebView UI builder для JUCE, SVG/HTML/CSS/JS export | GitHub repository недоступен 2026-11-18; marketplace описывает Elastic License 2.0 и отдельные commercial/pro features, поэтому не считать permissive donor |
| AriaModules | самостоятельная модульная visual system и custom controls | GPL-3.0 code; отдельные graphics/fonts имеют отдельные CC/OFL/custom terms |

## Практический workflow собственной UI-системы

1. Определить semantics: parameter, modulation, signal input, signal output, status, action.
2. Сделать собственные tokens: spacing, label sizes, states, colors и focus.
3. Хранить layout как spec/data, а не только как вручную нарисованный SVG.
4. Генерировать panel и component coordinates из одного источника.
5. Проверять overlap, touch/physical clearances, dark/light modes и 100% readability.
6. Отделять code license от asset/font/panel license.
7. Для firmware преобразовать rack grammar в pages, focus navigation и coarse/fine edit вместо буквального уменьшения панели.

## Что брать как донор

- **Permissive:** SAF core ISC modules, vcv-panel-gen code, Eurorack Panel Designer code.
- **Copyleft:** SP4T GPL-3.0-only и AriaModules GPL-3.0 — только для совместимого продукта или изучения архитектуры.
- **Conditional:** VCV Rack API/code/graphics — разные условия; проверять конкретный use case.
- **Reference only:** исчезнувший Faceplate repository до восстановления первичного LICENSE/source.

## Открытые проверки

- подтвердить exact files/modules SAF, используемые SP4T;
- проверить licenses panel SVG, fonts и bundled component assets SP4T;
- проверить, появился ли multi-speaker decoder и sound-field viewer после 2.0.4;
- проверить восстановление или новое местонахождение Faceplate repository;
- сравнить generated layout workflow с нашей будущей UI token system;
- не переносить desktop rack density на firmware без отдельного interaction prototype.
