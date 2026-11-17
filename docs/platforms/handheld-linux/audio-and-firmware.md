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
