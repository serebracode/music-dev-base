# Визуализация звучания: измерение, семантика и состояние

[RU](sound-visualization.md) | [EN](sound-visualization.en.md)

Источник-пример: [Rhythmer OS DESIGN.md](../../sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md), проверено 2026-11-19.

## Четыре разных задачи

| Тип | Вход | Что показывает | Риск |
| --- | --- | --- | --- |
| Signal | samples/time | waveform, spectrum, spectrogram | создаёт видимость точности без корректной шкалы и окна |
| Descriptor | вычисленные признаки | centroid, attack, roughness, loudness, DC/clipping | корреляция не равна человеческому смыслу |
| State/performance | notes, meters, pitch, pan, parameters | текущее музыкальное действие | не описывает полный сигнал |
| Semantic/symbolic | engine identity, category, metaphor | характер и поведение звука | художественный образ может восприниматься как измерение |

Эти слои можно сочетать, но нужно явно подписывать. AI-агент не должен называть символическую анимацию «спектром» или выводить акустический признак только из её формы.

## Что делает Rhythmer OS

Проект выбирает третий и четвёртый слои:

- двадцать engine-specific геометрических скульптур;
- разные формы для FM, resonators, wave surface, tape loop, drums и других identities;
- движение от track meter, held notes, pitch, pan, preset identity и selected kit pad;
- note strike расширяет форму, hold развивает tilt/roll/breathing, release следует meter;
- idle стабилен, input активирует движение.

Upstream прямо говорит: это не measured spectra, sampled waveforms и не per-pad meters. Поэтому интерфейс честно остаётся performance sculpture, а не псевдоанализатором.

## Инженерные ограничения

- native JUCE drawing, без новой graphics dependency;
- 320×240;
- screen-thread phase cadence 20 Hz;
- максимум 384 depth-sorted faces;
- только 16 bounded gesture records;
- без audio-thread taps, locks и allocations;
- contrast plates для title/preset;
- state кодируется не только brightness: используются labels, outlines, markers и icons.

Это сильный образец для firmware UI: визуальная выразительность имеет явный budget и не вмешивается в real-time audio.

## Связь с исследованием DigiTool

[Исследовательская основа](README.md) строит цепочку synthesis → acoustic features → perception → language. Геометрическая визуализация добавляет ещё один output layer:

`engine/state + verified descriptors + semantic labels → visual grammar`

Правильный процесс:

1. зафиксировать, какие входы реально измерены, а какие являются state/metadata;
2. выбрать visual variables: scale, density, curvature, motion, symmetry, fragmentation;
3. не назначать словам «яркий», «тёплый», «шероховатый» форму без user study;
4. хранить mapping version и rationale;
5. проверять recognition, controllability и false interpretation;
6. отделять sound QA от visual QA.

Rhythmer OS уже показывает правильное разделение: sound character измеряется отдельными renders с фиксированными note, velocity, gate/hold и диагностикой peak/RMS/DC/clipping, тогда как скульптура остаётся художественным performance layer.

## Минимальный протокол проверки

- **Truth test:** пользователь понимает, что измеряется, а что символизируется?
- **Identity test:** различаются ли engines без подписи и не создаёт ли форма ложных ожиданий?
- **State test:** note-on/hold/release, pitch и level читаются без задержки и дрожания?
- **Budget test:** worst-case frame time, faces, allocations и audio-thread isolation.
- **Accessibility test:** состояние не зависит только от яркости/цвета/движения.
- **Cross-language test:** semantic labels проверяются отдельно от визуальных метафор.

[Rhythmer OS](../devices/mpc-sample/README.md) · [тембр и музыкальный язык](../../sources/research-audio/README.md) · [firmware UI](../ui/firmware-patterns.md)

## Performance replay: 404tui

[404tui](../devices/sp-404mkii/404tui.md) связывает audio с pad hits, controllers, clock и observable status:

`audio + performance events + observable device state → explainable replay`

Это не spectrum и не semantic sculpture. Сила — связь «действие — звук»; предел — наблюдаемость. Непереданные события нельзя додумывать. QA: alignment, missing events, drift, latency и firmware/transport provenance.

## Экран Digitone II как отдельный предмет исследования

[Экранный язык параметров](../devices/digitone-ii/display-grammar.md) описывает stock-классификацию по стороннему источнику и отделяет её от custom Waverider overlays. Рисунок настройки не является измерением тембра. Следующий шаг — DN2-DISPLAY-001: шесть примеров экранов с фиксированными условиями, затем проверка пользы для Original/Variant. Атлас ещё не собран; семантическое соответствие форм не подтверждено.
