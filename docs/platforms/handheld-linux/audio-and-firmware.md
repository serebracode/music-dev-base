# Аудиоввод и firmware

## Рабочая модель

Вероятный встроенный капсюль → RK817 MICL / ADC → ALSA capture PCM → arecord или SDL capture → WAV / sample editor.

Mainline Linux даёт board-level route и RK817 codec API. dArkOS vendor-derived driver/state показывает Capture MIC Path; имена и поведение control не переносятся автоматически на другой image.

## Подтверждённая автором конфигурация

Автор ChooChooTracker сообщил: RG353V, ArkOS-based setup, Rockchip 4.19.172. После выбора Main Mic application meter и sampling работают; полезный signal находится в левом канале. Это hardware report, а не опубликованный raw WAV и не baseline для других firmware.

## Правила разработки

- Перед изменением mixer зафиксировать /proc/asound/cards, arecord -l/-L, control list и текущий state.
- Не принимать loopback/HDMI/USB/system playback за microphone.
- alsactl store сохраняет все mixer settings; проверять reboot отдельно.
- В audio callback не выполнять filesystem/network/UI work; фиксировать xruns, CPU и питание.
- Для каждой цели хранить profile: model, board revision, OS image, kernel, ALSA card, PCM, mixer route, input map и build ABI.

См. [hardware forensics](hardware-forensics.md) и [MIC-RG353V-001](mic-validation.md).

## TrimUI: обязательные проверки

- Не принимать ALSA USB-Audio card за DAC: проверить PCM playback/capture nodes и MIDI отдельно. См. NextUI #891.
- Не полагаться только на default/.asoundrc: в исследованной NextUI configuration bundled libasound их не применял; фактически открытый PCM нужно проверять.
- USB playback report не доказывает USB capture. Negative Brick Pro report и TruePOD coexist, поэтому нужна матрица exact device × OS × DAC/interface × app.
- На Brick Pro отдельно тестировать Wi-Fi on/off и soak: firmware issue #4 сообщает freezes/reboots.
- spruceOS issue #1616 связывает idle speaker noise с HpSpeaker Switch на конкретных builds. Control names/numid повторно перечислять на каждом image.
- MinUI-Zero ~115→~55 ms относится к emulator playback path; MIDI-to-sound, monitoring и round-trip измеряются отдельно.

Практическая архитектура и полный test plan: [TrimUI Brick / Brick Pro](trimui-brick-development.md).
