# Overtone 1.6 для Digitone II

Проверено: 2026-11-19. Upstream: [complex-ping/overtone](../../../sources/devices/elektron/complex-ping--overtone.md), release 1.6 от 2026-11-16, commit `8e56e1b1db1f32a8a69d4a8055e0d57ea4296035`.

Overtone — неофициальная custom firmware для **Digitone II OS 1.12**. Пользователь сам предоставляет официальный OS ZIP; browser/Python patcher создаёт новый `.syx`. Исходная или изменённая firmware Elektron в репозитории не распространяется.

## Что добавляет Overtone

### Machines

- **SOPHIE:** percussion/metal/pipes/kicks, port Schwung Sophie.
- **MACHINEDRUM:** TRX, EFM и P-I synthesis families, перенесённые из Machinedrum engines.
- **LOOP:** постоянно записываемый stereo looper до 8 секунд на track; sources включают tracks, main, inputs, USB и custom mix. Поддерживает slicing, tape/stretch modes, pitch/speed, overdub и crossfade.
- **THRU:** вывод другого track или custom source через собственные drive/filter/amp/pan/insert этого track.

### Per-track processing

Каждый track получает insert effect: flanger, phaser, chorus или reverb. Insert selection, mix и parameters поддерживают p-locks и modulation. Routing может быть pre/post filter; pre-filter stereo insert использует две voices на note.

Два envelope followers на sound могут слушать track, MAIN или IN и управлять любым destination. Два arpeggiators работают как note arp и step modulator. Они взаимно модулируются с LFO и followers; на MIDI tracks управляют external gear через notes и CC.

### Sequencing и performance

- GROOVE заменяет swing: step weights, presets, random groove, cycle length и modulatable drift.
- Instant pattern switch сохраняет позицию внутри bar.
- Parameter slides действуют на p-locks, lock trigs и insert effects.
- Knob UI показывает фактически звучащее значение после locks/slides/modulation.
- DSP LOAD screen показывает нагрузку и помогает обнаруживать overload.

## Версия 1.6

Release 1.6 добавляет arpeggiators, LFO и followers на MIDI tracks, а также slides на lock trigs. Patcher pack фиксирует stock SHA-256, expected output SHA-256 и имя `Overtone-1.6.syx`; builder выдаёт файл только при точном совпадении проверенного результата.

README сообщает, что **Overtone 1.4** прошёл device checks и установку с stock/Overtone. Для exact 1.6 отдельное утверждение о полном hardware pass в текущем README отсутствует. Поэтому статус 1.6: released, emulator/build-checked upstream; hardware coverage следует уточнять по release/issue перед установкой.

## Builder

[Overtone Builder](../../../sources/devices/elektron/complex-ping--overtone-site.md) — static browser application:

1. принимает только оригинальный Digitone II OS 1.12 ZIP;
2. обрабатывает его локально, без upload;
3. проверяет stock hash;
4. применяет copy instructions и собственные bytes;
5. rebuild/seal выполняется через vendored `dnfw`;
6. output доступен только при совпадении с tested SHA-256.

Python patcher требует Python 3.11+ и создаёт тот же build.

## Совместимость и данные

- Только Digitone II OS 1.12; любой другой input отклоняется.
- Projects остаются в Elektron format, но Overtone использует spare/unused values для собственных settings.
- Открытие Overtone projects на stock OS не проверено; хранить отдельную копию.
- GROOVE заменяет swing, сохранённый stock swing игнорируется.
- Overbridge знает только официальные names и ranges.
- Overtone не следует автоматически смешивать с модами OS 1.11 из `dn2_firmware_explore` или agent skill.

## DSP и ограничения

LOOP stretch, P-I и большое число SOPHIE/MACHINEDRUM voices могут довести DSP LOAD до 100% и вызвать crackles. PRE FLTR inserts удваивают расход voices. Это не абстрактная desktop-performance проблема: UI должен показывать нагрузку, а sound design учитывать voice/DSP budget.

## Установка и recovery

Обычная установка выполняется через Elektron Transfer по USB. Для возврата отправляется stock OS 1.12.

Если устройство не стартует:

1. включить с удержанием FUNC;
2. выбрать TRIG 4 / OS UPGRADE;
3. использовать LEGACY OS UPGRADE;
4. отправить stock 1.12 через **DIN MIDI**.

USB в Startup Menu не работает; upstream оценивает recovery примерно в 15 минут. Bootstrap, содержащий Startup Menu, Overtone не изменяет.

Перед установкой сохранить stock 1.12 ZIP/SysEx, checksum и backup projects; первый тест проводить на копии project и с контролируемым monitoring level.

## Связь с dnfw

Overtone включает неизменённую копию части `dnfw` для container/build/signing, но целится в OS 1.12. [dn2_firmware_explore](firmware-development.md) остаётся основным источником общей архитектуры ELE3/ColdFire/SHARC и recovery methodology.

## Лицензия

Overtone — AGPL-3.0-or-later, поскольку patcher включает AGPL-licensed dnfw. SOPHIE и другие ports имеют отдельные credits. Это copyleft/reference source, не permissive donor для закрытого продукта.

[Repository card](../../../sources/devices/elektron/complex-ping--overtone.md) · [Builder card](../../../sources/devices/elektron/complex-ping--overtone-site.md) · [Digitone modding agent skill](../../../sources/agent-skills/complex-ping--digitone-2-modding-skill.md)
