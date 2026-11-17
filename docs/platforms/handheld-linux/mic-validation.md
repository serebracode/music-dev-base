# MIC-RG353V-001: независимая проверка встроенного микрофона

Статус: **частично закрыт внешним hardware report**. Разработчик ChooChooTracker сообщил об успешной записи голоса на RG353V / ArkOS-based / Rockchip 4.19.172 после включения Main Mic. Этот план нужен, чтобы независимо зафиксировать audio quality и воспроизводимость.

## Read-only Linux discovery

~~~bash
uname -a
cat /etc/os-release
cat /proc/asound/cards
arecord -l
arecord -L
amixer -c <CARD> scontrols
amixer -c <CARD> cget name='Capture MIC Path'
~~~

Зафиксировать реальную ALSA card, kernel, image и наличие control. Отсутствие именно этого имени не является диагнозом: driver может отличаться.

## Capture при найденном control

~~~bash
alsactl store -f "$HOME/rg353v-before.state"
amixer -c <CARD> cset name='Capture MIC Path' 'Main Mic'
arecord -D plughw:<CARD>,0 -f S16_LE -r 48000 -c 2 -d 10 mic-test.wav
alsactl restore -f "$HOME/rg353v-before.state"
~~~

Это шаблон, не универсальная команда. Report ChooChooTracker указывает полезный сигнал в левом канале, поэтому двухканальный capture помогает это проверить. Формат — запрос ALSA plug layer, не установленная характеристика ADC.

## Критерий независимого результата

Записать тишину, речь, тихую речь и транзиент при отключённых внешних устройствах; сохранить raw WAV, SHA-256, RMS/peak/noise floor, команду и logs. Прослушать запись вне устройства. Отдельно проверить reboot после alsactl store.

Создать tests/MIC-RG353V-001.md с model, board revision, OS/build, kernel, ALSA card, PCM, mixer route, external connections, command, format, logs URL, WAV SHA-256 и result pass/fail/inconclusive.

См. [hardware report](hardware-forensics.md). Не сверлить корпус и не менять плату ради поиска акустического порта до фото/измерений.
