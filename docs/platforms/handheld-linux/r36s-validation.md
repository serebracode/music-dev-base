# R36S — план аппаратной проверки `R36S-DEV-001`

**Статус: needs validation.** Этот документ не заявляет ни одного device-validated результата.

## Чек-лист

- [ ] Зафиксировать PCB/panel и сохранить штатную microSD, BOOT, DTB и boot configuration.
- [ ] Записать image, release, kernel, libc, SDL, ALSA-карты и input map.
- [ ] Запустить native SDL2 640×480, проверить все buttons/axes и CPU для waveform/step-grid.
- [ ] Проверить speaker/jack, channel map, hotplug, xruns и 30–60 минут устойчивого аудио с SD I/O.
- [ ] Проверить конкретный USB-MIDI controller до/после запуска приложения, endpoints и влияние на playback.
- [ ] Проверить OTG только с верным DTB, backup и известным recovery path.
- [ ] Проверить atomic save/reopen после reboot; приложить raw logs, screenshots и measured WAV.

## Шаблон отчёта

```text
ID: R36S-DEV-001
model/revision, board marking, panel/dtb:
OS image/release/kernel, libc/SDL/ALSA:
app commit/build hash:
USB devices / power, PCM/MIDI endpoints:
buffer/period/format/sample rate, latency method:
xruns, save/reopen result:
PASS | FAIL | INCONCLUSIVE; raw evidence:
```

Красные флаги: подбор случайного DTB, действия с boot без backup, вывод «звук работает» только по UI meter и копирование кода/asset без условий лицензии.
