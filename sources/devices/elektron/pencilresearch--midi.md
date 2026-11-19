# pencilresearch/midi

- **URL:** https://github.com/pencilresearch/midi
- **Автор / организация:** Pencil Research
- **Тип:** репозиторий данных
- **Раздел и теги:** MIDI, CC, NRPN, Digitone II, parameter mapping
- **Задача:** Использовать таблицу Digitone II как проверяемую гипотезу mapping для контроллеров и редакторов.
- **Краткое содержание:** Репозиторий собирает унифицированные CSV-таблицы MIDI-параметров устройств. Файл Elektron/Digitone II.csv содержит группы, display ranges, CC/NRPN и scale metadata.
- **Статус знаний:** по документации
- **Доступность:** доступен
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** Открыт текущий CSV и repository metadata; значения не сверялись с устройством или официальным manual.
- **Версия / tag / commit:** commit 215c64e8d3b33e0b248f62f75531b409a002ea2f
- **Лицензия / условия:** LICENSE не подтверждён; данные reference only до проверки условий
- **Язык / платформы / зависимости:** CSV; любое ПО с явным parser/schema
- **Устройство / прошивка / транспорт:** Digitone II; firmware coverage не указана; MIDI CC/NRPN
- **Связанные записи:** [digi-roll](zooloo303--digi-roll.md), [MIDI specifications](../../midi-sysex/midi-specs.md)

## Полезные детали

Таблица удобна как импортируемый seed, но каждое поле должно хранить provenance, firmware и verification state. Не смешивать internal p-lock paramId с CC или NRPN.

## Ограничения и следующий шаг

Не отправлять значения на устройство автоматически. Сначала schema validation и controlled read-only comparison.
