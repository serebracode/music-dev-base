# TrimUI Brick: аппаратные возможности за пределами игрового frontend

Дата исследования: 2026-11-30. Цель: обычный Brick, с отдельной проверкой модели и ревизии. Это сводка documented/external-report, не локальный hardware test. 

## Карта источников

- [DTS Shaun Inman](../../../sources/platforms/handheld-linux/trimui--shauninman-device-tree.md) — устройство и отключённые датчики.
- [Hardware Testing](../../../sources/platforms/handheld-linux/trimui--hardware-testing.md) — питание, нагрев, UART.
- [Per-LED Hardware](../../../sources/platforms/handheld-linux/nextui--brick-per-led-research.md) — адресация, сбой драйвера, ограничения модели.
- [TrimUI Resources / brickio](../../../sources/platforms/handheld-linux/trimui--resources.md) — существующая карточка; sysfs, audio/MIDI, USB.
- [Altstrument](../../../sources/platforms/handheld-linux/altstrument--trimui-brick.md) — вторичный индекс приложений.

## Возможности и границы

| Функция | Evidence и статус | Применение / следующий шаг |
| --- | --- | --- |
| 14 RGB LEDs | External report; 8 верхних, F2/F1, L1/L2/R2/R1 | VU, beat, step sequencer; низкая яркость, rate limit; проверить карту и зависание драйвера |
| Rumble | GPIO 227 указан в TrimUI Resources по muOS | Тактильный метроном; проверить timing, интенсивность, питание |
| Side switch | GPIO 243 по TrimUI Resources | Режимы интерфейса; проверить состояние и debounce |
| Display color temperature | `/sys/class/disp/disp/attr/color_temperature` описан для muOS | Ночной режим; проверить наличие и диапазон на конкретном образе |
| Battery / charger | AXP2202 paths в TrimUI Resources | Capacity, voltage, USB online, telemetry; единицы и polling проверить |
| Thermal | thermal_zone0/temp описан; другие зоны зависят от DTB и драйвера | Список type/temp; не считать CPU/GPU/DRAM отдельными сенсорами без чтения |
| RTC | Проверить /dev/rtc*, rtc class, сохранение времени и alarm; внешний AT8563 в опубликованном DTS выключен | Таймер/будильник; wake-from-off не подтверждён |
| UART | 3.3 V TX/RX/GND проверены автором на TG3040 rev1.0 | Диагностика boot/kernel; не модифицировать устройство без отдельного поручения |
| Built-in mic | Известные reports и проекты в [разработке Brick](trimui-brick-development.md) | WAV, шум, чувствительность, channel mapping; калибровка для SPL |
| USB Host | Внешние audio/MIDI по reports | Отдельная enumeration PCM/MIDI; powered hub для нагрузки |
| USB Gadget | В исследованном MustardOS доступны FunctionFS, mass storage, MTP, PTP; vendor clock link работает по отчёту автора | Standard UAC1/UAC2 и MIDI gadget отсутствуют в данном ядре; не путать с host |
| USB isochronous | Один IN или OUT endpoint привязывался в эксперименте; одновременно оба не привязывались; передачи данных не доказано | Research-only; native audio gadget не обещать |
| Accelerometer MIR3DA, light/proximity STK3x1x | Отключённые nodes и twi1 в опубликованном DTS | Не доказано наличие компонентов, не включать вслепую |
| Compass, gyro, GPS, barometer, IR | Не подтверждены для обычного Brick | Не включать в product requirements. Возможности Pro/Hammer отдельно |
| Wi-Fi, Bluetooth, eMMC | Документированы; конкретные режимы зависят от OS | Network/MIDI experiments и хранение; eMMC не изменять |

## Hardware Diagnostics — план локальной проверки

1. Сохранить model/board, firmware/kernel, active DTB, перечень драйверов, sysfs, input devices, ALSA PCM/MIDI и USB role. Сначала read-only, никаких изменений bootloader, DTB и eMMC.
2. Сопоставить thermal_zone*/type и temp; power_supply capacity/voltage_now/online; rtc availability и persistence.
3. LED: тест каждого канала и позиции на малой яркости; сначала статический кадр, потом ограниченная частота обновления. Проверить блокировки, восстановление LED state и отсутствие влияния на audio xruns. Не выполнять I/O в realtime audio thread.
4. Проверить rumble/side switch и color temperature только после установления корректного API для OS; сохранить и восстановить состояние.
5. USB host и gadget тестировать отдельно; для gadget — отдельная сессия без запущенного приложения, проверить UDC и функции, затем enumeration и реальную передачу. Не считать bind успехом аудиопотока.
6. Сравнить потребление, нагрев и аудиостабильность при RGB off/low, screen low/high, Wi-Fi off/on и одинаковой DSP-нагрузке. Не использовать высокую яркость как default.
7. Зафиксировать результаты с model/revision, image/kernel, версией приложения и датой. Только после этого менять evidence на device-verified.

Идеи приложений: хроматический тюнер/спектроанализатор, диктофон, LED/VU и тактильный метроном, MIDI monitor, USB clock link, battery/thermal monitor. Измерение абсолютного SPL требует калибровки. Компас без доказанного магнитометра не планировать.
