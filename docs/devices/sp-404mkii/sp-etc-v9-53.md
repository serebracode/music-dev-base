# SP-ETC Sound Generator + Kits v9.53

Проверено: 2026-11-19. Это технический срез опубликованного patcher и upstream commit `95aa2cb3d388ccf627c6276120a025a98c256307`. Нового номера версии после v9.53 не найдено; обновлена и расширена публичная документация.

## Состав

- **Sound Generator:** четыре голоса, 17 добавленных волн, девять envelope/filter presets, 34 scales и arpeggiator.
- **Drum kits:** 13 синтезируемых наборов без samples: TR-808, DR-110, KPR-77, Lel' UDS, TR-909, TR-606, SDS-V, Mini Pops 7, CR-78, CR-8000, TR-707, TR-727 и FM kit.
- **Guitar synth:** 32 sounds в двух banks; single-note leads/basses и chord voices. Пять страниц параметров, включая tracking, shape и filter.
- **Pad tools:** bounce in place, per-pad envelopes, note repeat, расширенные chromatic scales.
- **Effects:** доступ к hidden parameters и input-FX pages; состояние может сохраняться.
- **Always on:** DOOM OS 0.6.1 build ED5E, faster boot и resample-start correction.

## MIDI

SP-ETC добавляет отдельный MIDI channel для melodic и drum modes. На старте kits используют channel 10, Sound Generator — channel 16; channel 16 также является stock control channel, поэтому для sequencing разумно выбрать свободный 11–15.

- Notes 36–51 играют pads 1–16 drum kit.
- Sound Generator принимает polyphonic notes с четырьмя voices.
- Melodic LEVEL масштабирует velocity: `velocity × LEVEL / 127`.
- Synth CC: TYPE 70, FREQ 71, LEVEL 72, DUTY 73, BALANCE 74, ENV 75, TUNE 76.
- Arpeggiator CC: 33–36.
- Drum parameters распределены по CC 20–31, 40–63 и 102–117.
- CC 123 делает note release/panic; CC 120 дополнительно гасит voices.
- При включённом stock PAD Note Out pads, arpeggiator и guitar notes могут идти на MIDI out.

Точную таблицу перед реализацией сверять с upstream `synth/KITS_MIDI.md`; это интерфейс мода, не официальная MIDI specification Roland.

## Guitar input

Guitar/bass подключается во front INPUT с MIC/GUITAR в положении GUITAR и включённым EXT SOURCE. Документация требует clean input и gain ниже красного clipping indicator: distortion и слишком высокий уровень ухудшают pitch/chord tracking. Guitar notes могут управлять Sound Generator или kits и передаваться наружу по MIDI.

## Установка и rollback

Patcher принимает только чистый `SP404MKII_APP1.bin` из официального Roland 5.52 update. Processing выполняется локально в browser; уже patched file и другая версия отклоняются. На SD кладутся patched APP1 и неизменённый официальный APP0.

Перед установкой:

1. сохранить samples/projects и исходную пару APP0/APP1;
2. записать checksum исходного и patched APP1;
3. тестировать с низким уровнем monitoring;
4. проверить boot, load/save, audio, MIDI и возврат на stock;
5. для rollback снова установить оригинальные 5.52 APP0/APP1.

Установка заменяет stock, DOOM OS или более старый SP-ETC. Переход с DOOM OS новее 0.6.1 возвращает bundled DOOM OS к 0.6.1; новые settings/patterns могут не перенестись.

## Evidence и ограничения

Upstream сообщает о сотнях emulator/reference checks и hardware tests промежуточных guitar-synth builds. При этом changelog прямо указывает: **точный combined build v9.53 не был hardware-verified** на момент публикации. Поэтому статус базы: documented + partial upstream hardware evidence, local/device verification отсутствует.

Hidden FX способны давать высокий gain, feedback или resonance. Опасные Compressor MODE и Super Filter settings из ранних builds удалены, но это не делает остальные параметры безопасными на любой громкости.

[Карточка repository](../../../sources/devices/roland/tracelistener--sp-etc.md) · [карточка сайта/patcher](../../../sources/devices/roland/tracelistener--sp-etc-site.md) · [альтернативные firmware](alternative-firmware.md)
