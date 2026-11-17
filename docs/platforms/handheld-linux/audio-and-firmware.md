# Аудиоввод и firmware

## Рабочая модель, а не схема устройства

```
встроенный микрофон [? физическое подключение не подтверждено]
  → RK817 analog input / codec
  → ADC + ALSA card
  → ALSA PCM capture
  → arecord или SDL capture
  → WAV
```

Mainline Linux показывает board-level route и RK817 codec API; dArkOS показывает отдельный vendor-derived путь с `Capture MIC Path`. Эти уровни нельзя смешивать: наличие control в исходнике одной ветки не гарантирует его имя и действие в другой ОС.

## Правила разработки

- Не менять `asound.state` или mixer до read-only диагностики.
- Сначала определить карту из `/proc/asound/cards`, `arecord -l`, `arecord -L` и список controls.
- Не принимать ALSA loopback/HDMI/USB/system playback за микрофон.
- В аудиопотоке приложения не выполнять filesystem/network/UI work; фиксировать xruns, CPU и питание.
- Для каждого target хранить profile: model, board revision, OS image, kernel, ALSA card, PCM, mixer route, input map и build ABI.

## Совместимость приложений

SDL capture в ChooChooTracker доказывает функцию приложения, а не готовность конкретного RG353V capture route. GrainBrick подтверждает микрофон на Original TrimUI Brick + KNULLI, не на RG353V. ECHOFIELD — переносимый открытый reference для R36S, но его USB capture в указанном состоянии не работает.
