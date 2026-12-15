# Biodata Sonification / Biofeedback & Generative Instruments

Статус: техническое исследование, 15 декабря 2026. Это синтез первичных репозиториев и научных контрольных источников, а не утверждение, что растения или мицелий «исполняют музыку». Измеряется электрический/электрохимический сигнал; музыкальное поведение задаётся нашим mapping и генеративным алгоритмом.

## Краткий вывод

В источниках есть два разных измерительных класса:

1. **Активная проводимость/сопротивление** — источник возбуждения (555/RC или voltage divider) и измерение изменения ответа. Хорошо подходит для повторяемого MIDI-контроллера, но сигнал зависит от контакта, влажности, электродов и схемы.
2. **Пассивный дифференциальный потенциал** — высокоимпедансный ADC измеряет разность напряжений между электродами (например ADS1115). Это не «звук растения» и не абсолютный потенциал; нужны common-mode, шум, дрейф и контрольные измерения.
3. **Акустический/контактный датчик** — отдельный класс и не должен смешиваться с электрическими измерениями.

Два независимых музыкальных режима: **direct sonification** (сигнал влияет на pitch/CC/амплитуду почти напрямую) и **generative mode** (статистики окна управляют вероятностями, нотами, ритмикой и параметрами синтеза). Сравнивать их нужно на одинаковых raw-сессиях.

## Архитектура

`electrodes → protection/input stage → ADC or pulse timer → timestamped raw stream → calibration/filter → feature window → mapping/event policy → MIDI/OSC/CV/audio`

Минимальный протокол raw: `timestamp_us, channel, value, range, gain, calibration_id, dropped`. Не отправлять только ноты: без raw нельзя отличить sensor event от mapping event.

## Аппаратные подходы

| Подход | Измеряется | Примеры | Сильные стороны | Риски |
| --- | --- | --- | --- | --- |
| 555/RC + timer | pulse width/frequency, зависящие от conductance | MIDIsprout, BreadboardKit, Plant-Synthesiser | дешёвый Arduino, class-compliant MIDI, повторяемая event-модель | активное возбуждение, дрейф таймера, контакт/влажность |
| Voltage divider + ADC | изменение напряжения/условного сопротивления | plant-synth | простой BOM, легко читать ADC | нагрузка на объект, нелинейность, mains/EMI |
| Differential high-Z ADC | малый потенциал между электродами | PlantPulse ADS1115 | common-mode rejection, raw millivolt stream | очень малый сигнал, grounding, drift, не абсолютная «биоактивность» |
| ESP32/RP2040 host | ingest, filtering, MIDI/BLE/OSC, synthesis | BiodataFeather, Pocket SCION | разделение sensor/audio, Wi‑Fi/BLE, PIO/DMA | RTOS/network jitter, power, license of firmware/components |

Типовой безопасный тракт: батарейное низкое напряжение, ограничение входа, high-impedance buffer/differential ADC, отдельное питание аудио и sensor ground. Не подключать электроды к сети и не использовать этот материал как медицинскую схему.

## Источники и достоверность

Полная матрица: [source-matrix.md](source-matrix.md). Ключевые открытые реализации: MIDIsprout, BiodataFeather, midi-biodata, Pocket SCION, PlantPulse, Free Modular Biodata, Plant Synth. MycoSense помечен как scaffold/demo, а не доказанный многоканальный биосенсор; закрытые движки и коммерческий Pocket SCION отделены от открытого кода.

## Алгоритмы

Подробно: [algorithms.md](algorithms.md). Воспроизводимые базовые операции:

- окно (x_0..x_{N-1}): (mu = rac1Nsum x_i), (sigma = sqrt{rac1Nsum(x_i-mu)^2}), (Delta = x_{last}-mu);
- robust baseline: median + MAD или EMA (hat{x}_t=alpha x_t+(1-alpha)hat{x}_{t-1});
- event: (|x-hat{x}| > ksigma), затем hysteresis, debounce и refractory period;
- mapping: normalize(clamped feature) → note/CC/pitch bend; deterministic seed для generative paths;
- timestamps/ISR только собирают данные; DSP и MIDI policy работают вне ISR/audio callback.

BreadboardKit следует отдельно проверить на `analyzeSample()`, окне и условии `delta > stdevi * threshold`; это observation target, не перенесённый код.

## TrimUI Brick

Для обычного TrimUI Brick подтверждён только общий Linux/handheld-контекст из существующих карточек. USB host/MIDI/BLE/ALSA/Wi‑Fi/OSC нельзя считать доступными без device test. Практичный кандидат: внешний ESP32/RP2040 → USB serial или class-compliant MIDI → Brick; отдельный replay из CSV; SDL UI и audio thread отдельно от ingest. Матрица и команды — [brick.md](brick.md).

## Интеграции

Интеграции Digitone II, SP-404MKII, MPC One G2 и Ableton — в [integrations.md](integrations.md). Сначала определить MIDI host/device, channel, CC/NRPN/SysEx и clock; не предполагать BLE или CV.

## Безопасность и лицензии

Не публиковать proprietary firmware, dumps, manuals, samples или коммерческие изображения. Для доноров проверять code/hardware/assets/data отдельно: MIT/Apache/CC0 не распространяются автоматически на dependencies и logos; GPL/copy-left требует соответствующих условий. Не проводить биологические или аппаратные тесты без оборудования и не выдумывать результаты.
