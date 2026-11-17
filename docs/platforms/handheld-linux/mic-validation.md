# MIC-RG353V-001: воспроизводимая проверка встроенного микрофона

Статус: **open**. Выполнять только на физической RG353V; не передавать в базу серийный номер, пароли, MAC-адреса или закрытые system images.

## 0. Контроль Android

Без гарнитуры и USB-audio записать голос штатным recorder, сохранить результат и отметить реальный формат файла. Повторить отдельно с гарнитурой. Это различает контрольный Android path, но не подтверждает Linux.

## 1. Read-only Linux discovery

```bash
uname -a
cat /etc/os-release
cat /proc/asound/cards
arecord -l
arecord -L
amixer -c <CARD> scontrols
```

Зафиксировать dmesg-ошибки RK817/I²S/ASoC, реальное имя ALSA card и наличие/отсутствие `Capture MIC Path`. Отсутствие этого имени не является диагнозом: driver может отличаться.

## 2. Capture только при найденном control

```bash
alsactl store -f "$HOME/rg353v-before.state"
amixer -c <CARD> cset name='Capture MIC Path' 'Main Mic'
arecord -D plughw:<CARD>,0 -f S16_LE -r 48000 -c 1 -d 10 mic-test.wav
alsactl restore -f "$HOME/rg353v-before.state"
```

Это шаблон, не универсальная команда. Перед каждым шагом сверить card/PCM/control с фактическим выводом. Формат 48 kHz mono — запрос ALSA plug layer, не установленная аппаратная характеристика.

## 3. Защита от ложного положительного результата

Записать тишину, голос/щёлчки у корпуса и повтор без внешних устройств. Прослушать WAV на другом устройстве; проверить пики/спектр. Loopback, playback monitor, HDMI и USB-аудио не являются доказательством.

## Результат

Создать `tests/MIC-RG353V-001.md` с model, board revision, OS/build, kernel, ALSA card, PCM, mixer route, external connections, command, recording format, log URL, SHA-256 WAV, result `pass|fail|inconclusive` и датой. Только `pass` с прослушанным голосом подтверждает встроенный mic для этой связки hardware/firmware.
