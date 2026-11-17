# MOTU M2

[RU](README.md) | [EN](README.en.md)

MOTU M2 — аудиоинтерфейс, а не программируемый sampler/synth. Поэтому его раздел намеренно компактнее: полезны USB-аудио, драйверы, clock/latency и воспроизводимые измерения; данных для device-specific MIDI/SysEx или firmware research пока не найдено.

## Для разработки музыкального ПО

- Подключать как USB Audio Class-compliant устройство там, где это поддерживает ОС; на macOS class-compliant режим особенно важен для тестов.
- На Windows тестировать отдельно нативный MOTU driver/ASIO и class-compliant path, если он доступен: это разные backend/latency условия.
- Фиксировать sample rate, buffer size, bit depth, input gain, monitoring path и версию драйвера при каждом измерении.
- Не принимать измерение round-trip latency за свойство модели без указания ОС, драйвера, DAW/API и buffer.

## Граница знаний

В отличие от Digitone II, MPC и SP-404MKII, у M2 в текущей выборке нет открытого device protocol или формата проектов, который оправдывает глубокий раздел reverse engineering. Здесь будет расти только проверенная база по audio I/O, driver behaviour и тестовым методикам.

## Источники

- [MOTU M2 user guide](https://motu.com/en-us/download/product/487?download=2268&product=481) — сверять актуальность документа и драйвера перед тестом.
- [MOTU downloads](https://motu.com/en-us/download/) — первичная точка проверки драйверов/прошивок.

Не архивировать драйверы или PDF в Git без разрешения производителя и отдельной политики хранения.
