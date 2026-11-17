# Альтернативные firmware и OS layers для SP-404MKII

Статус: экспериментальный слой. Эти проекты не являются независимой заменой всей платформы: они патчат официальный Roland System Program 5.52, прежде всего `SP404MKII_APP1.bin`. Не смешивать их с официальным MIDI/API и не считать их совместимыми друг с другом.

## Что найдено

| Проект | Основа | Для чего интересен | Статус |
| --- | --- | --- | --- |
| [DOOM OS](../../../sources/devices/roland/klangfeld-labs--doom-os.md) | stock 5.52 | графический sequencer, piano roll, mixer, instruments, parameter locks, automation | основной OS layer |
| [SP-ETC](../../../sources/devices/roland/tracelistener--sp-etc.md) | DOOM OS 0.6.1 + stock 5.52 | sound generator, kits, guitar synth, per-pad envelopes, скрытые FX-параметры | fork; своя ветка и свой baseline |
| [DOOM OS MIDI Conductor](../../../sources/devices/roland/danielmcc123--doom-os-midi-conductor.md) | DOOM OS 0.7.4 + stock 5.52 | DIN MIDI sequencing внешних synths, CC pages, MIDI FX и project-level routing | отдельная прошивка, не addon поверх уже установленного DOOM OS |
| [Side-Piece](../../../sources/devices/roland/freakier-firmware--side-piece.md) | stock 5.52 | multi-bus FX, LFO, ducker, Euclidean lanes, frequency chop | закрытый patcher, open beta |
| [Tallfree](../../../sources/devices/roland/mudb0y--tallfree.md) | stock 5.52 | screen reader и accessibility | не OS layer в обычном смысле |

## Самое важное: не складываются друг на друга

Каждый из перечисленных patcher-проектов строит новый `APP1` из чистого официального 5.52. Патчер обычно отклоняет уже модифицированный файл. Установка одного варианта заменяет другой; особенно осторожно со SP-ETC: его README указывает базу DOOM OS 0.6.1, поэтому переход с более нового DOOM OS может оставить samples/projects, но не перенести новые settings или patterns.

## Зачем это ценно для базы знаний

В этих работах есть не только «фичи», но и хороший материал для проектирования музыкального ПО:

- визуальный step sequencing, piano-roll и быстрые edit operations на 16 pads;
- parameter locks, automation, undo/redo и сохранение дополнительного состояния вместе с project;
- распределение одного physical UI между sampler, MIDI routing, synth engines и effects;
- требования real-time DSP: CPU headroom, level safety, recovery path и тесты emulator/hardware;
- разделение stock-compatible данных и расширенных метаданных.

Это гипотезы и опыт проектирования, а не источник спецификации Roland.

## Безопасный протокол эксперимента

1. Зафиксировать модель, текущую версию system program и фото/экспорт критичных проектов.
2. Сохранить **нетронутую** пару stock 5.52 APP0/APP1, её checksum и источник отдельно от модов.
3. Сделать полный backup SD/проектов; тестировать сначала на копии карты.
4. Выбрать ровно один patcher и убедиться, что он принимает именно чистый stock file.
5. Первый запуск — с пониженным уровнем мониторинга; у SP-ETC задокументированы опасно громкие варианты hidden FX.
6. Проверить boot, project load/save, audio, MIDI и rollback на тестовом проекте.
7. В журнале сохранить мод, build, base firmware, checksum patched APP1, дату и фактический результат на устройстве.
8. Откат — официальным Roland updater с исходными файлами той же версии; не стирать recovery-copy до успешного возврата.

Нельзя класть Roland firmware в этот репозиторий без явного права на распространение. Здесь хранятся только собственные конспекты, checksums и ссылки на исходные проекты.
