# music-dev-base

[Русский](README.md) | [English](README.en.md)

Личная, структурированная база знаний по разработке музыкального ПО: DSP, плагины, MIDI, интерфейсы, протоколы и программируемые устройства. Здесь хранятся собственные конспекты и проверяемые карточки источников — не зеркала чужого кода, firmware или документации.

## Состояние базы

**Актуально на 18 ноября 2026.** База содержит технические разделы по DSP, MIDI/SysEx, аудиофреймворкам, UI, примерам софта по платформам, устройствам и portable Linux platforms. В квартальном мониторинге — **86 внешних источников**; он сообщает об изменениях, но не обновляет знания автоматически.

| Область | Что уже есть | Ключевой статус |
| --- | --- | --- |
| [Примеры софта по платформам](docs/software-examples/README.md) | desktop plug-ins, Apple, web, MPC, norns, SP-404MKII, handheld Linux | единая матрица; GrainBrick Beta 2.0 и BrickWorld suite проверены |
| [Интерфейсы](docs/ui/README.md) | desktop/plugin, web, firmware, norns, выбор UI-стека | принципы и первоисточники |
| [Digitone II](docs/devices/digitone-ii/README.md) | документация, SysEx, инструменты и исследования | зависит от версии firmware |
| [MPC One G2 / MPC OS](docs/devices/mpc-one-g2/README.md) | MIDI, проекты, SDK внешних VST2-плагинов | G2-совместимость требует hardware test |
| [SP-404MKII](docs/devices/sp-404mkii/README.md) | MIDI, проекты, OS layers включая DOOM OS | альтернативные firmware экспериментальны |
| [MOTU M2](docs/devices/motu-m2/README.md) | USB audio и измерительный слой | не firmware-раздел |
| [Handheld Linux](docs/platforms/handheld-linux/README.md) | RG353V, Android/Linux/OS boundaries, ALSA, UI, приложения | voice capture подтверждён автором ChooChooTracker на одной ArkOS-based конфигурации; независимый WAV/quality test — **open** |

«По документации» означает подтверждение источником, а не испытание кода или оборудования. Для hardware-утверждения всегда нужны модель + ОС/firmware + версия + фактический результат.

## Старт для человека и агента

1. Прочитать **состояние базы** и выбрать маршрут ниже.
2. Открыть профиль устройства или платформы, а затем его первичные источники.
3. Считать `open`, «гипотезу» и «по документации» разными статусами; не повышать их без теста.
4. Новый результат добавить как собственную заметку или карточку источника, с моделью, ОС/firmware, версией и способом проверки.
5. После содержательного изменения обновить эту страницу: состояние, открытые вопросы и маршруты.

## Реестр открытых проверок

| ID | Что отсутствует | Следующий шаг | Раздел |
| --- | --- | --- | --- |
| `MIC-RG353V-001` | Независимый WAV/quality test и reboot persistence RG353V mic | Повторить report автора с raw WAV, OS build, ALSA route и логами | [протокол](docs/platforms/handheld-linux/mic-validation.md) |
| `MPC-G2-VST` | Результат установки и нагрузки внешнего VST2 на MPC One G2 | Собрать, просканировать и проверить на G2 | [профиль](docs/devices/mpc-one-g2/plugin-development.md) |
| `SOURCE-LICENSES` | Разрешение на перенос чужого кода, firmware и ассетов | Проверить конкретный LICENSE/NOTICE до импорта | [правила](CONTRIBUTING.md) |

## Быстрый переход

| Нужно сделать | Куда идти |
| --- | --- |
| Найти пример софта или архитектуры для конкретной платформы | [Примеры музыкального софта по платформам](docs/software-examples/README.md) |
| Найти DSP, MIDI/SysEx, plugin API или конкретный источник | [Каталог источников](sources/README.md) |
| Спроектировать VST/AU/web/firmware UI | [Интерфейсы музыкального ПО](docs/ui/README.md) |
| Разрабатывать для портативного ARM/Linux устройства | [Handheld Linux platforms](docs/platforms/handheld-linux/README.md) |
| Проверить источник, лицензию, доступность или версию | [Карточки источников](sources/README.md) → [квартальный мониторинг](maintenance/README.md) |
| Работать с конкретным прибором | [Документация устройств](docs/devices/README.md) |
| Добавить новую тему или результат исследования | [Как добавлять источники](CONTRIBUTING.md) и [шаблон карточки](templates/source.md) |
| Работать с устройством безопасно | сначала прочитать его профиль, затем test plan и ограничения |

## Карта базы

### Знания и исходники

- [Примеры музыкального софта по платформам](docs/software-examples/README.md)
- [DSP](sources/dsp/README.md)
- [MIDI и SysEx](sources/midi-sysex/README.md)
- [Аудиофреймворки и API плагинов](sources/audio-frameworks/README.md)
- [Интерфейсы музыкального ПО](docs/ui/README.md) · [их источники](sources/ui/README.md)
- [Handheld Linux platforms](docs/platforms/handheld-linux/README.md) · [их источники](sources/platforms/handheld-linux/README.md)

### Устройства

- [Elektron Digitone II](docs/devices/digitone-ii/README.md) · [источники Elektron](sources/devices/elektron/README.md)
- [Akai MPC One G2 / MPC OS](docs/devices/mpc-one-g2/README.md) · [источники Akai](sources/devices/akai/README.md)
- [Roland SP-404MKII](docs/devices/sp-404mkii/README.md) · [источники Roland](sources/devices/roland/README.md)
- [MOTU M2](docs/devices/motu-m2/README.md)

### Поддержка базы

- [Полный каталог](sources/README.md)
- [Квартальная проверка внешних источников](maintenance/README.md)
- [Шаблон записи](templates/source.md)
- [Инструкция добавления](CONTRIBUTING.md)
- [Правила работы](AGENTS.md)

## Как читать статусы

- **по документации** — утверждение есть в первичном источнике;
- **проверено локально** — воспроизведено вне устройства;
- **проверено на устройстве** — есть конкретная модель, ОС/firmware, процедура и результат;
- **гипотеза / open** — вопрос не закрыт; не использовать как факт.

При каждом существенном дополнении обновляются оба корневых README: состояние, быстрый маршрут и затронутые разделы. Полный перечень отдельных источников остаётся в каталогах: это сохраняет стартовую страницу читаемой и не скрывает ни одной карточки.