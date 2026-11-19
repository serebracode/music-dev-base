# elekloader/digiemu

- **URL:** https://github.com/elekloader/digiemu
- **Автор / организация:** elekloader / contributors
- **Тип:** репозиторий, эмулятор и техническая документация
- **Раздел и теги:** Elektron, firmware emulation, ColdFire, SHARC, Unicorn, MIDI, audio
- **Задача:** Изучить воспроизводимую эмуляцию firmware Elektron, headless-проверки custom builds, timing, audio/MIDI и evidence-driven reverse engineering.
- **Краткое содержание:** digiemu запускает пользовательскую копию firmware Digitakt mk1, Digitone mk1, Model:Cycles и Model:Samples на эмулируемом ColdFire CPU, с UI, +Drive, MIDI и живым 48 kHz audio. Для Digitone mk1 отдельно эмулируется второй CPU с собственным FM voice engine firmware. Проект содержит firmware checker, headless session и большой корпус технической документации, но не распространяет firmware Elektron.
- **Статус знаний:** по документации
- **Доступность:** доступен
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** Прочитаны README, LICENSE, MODELS.md, индекс mk1-документации, TOOLS, FINDINGS и repository metadata на закреплённом commit; код и готовые приложения не запускались.
- **Версия / tag / commit:** 6f2d619fd1bc9579a62868688fc6bdd1dcf844db
- **Лицензия / условия:** README заявляет GPL-2.0-or-later; корневой LICENSE содержит текст GPL-2.0. Copyleft-код, не permissive donor для закрытого продукта. Лицензия проекта не распространяется на пользовательскую firmware Elektron.
- **Язык / платформы / зависимости:** Python 3.12, patched Unicorn/QEMU code; Windows 11, Apple silicon macOS; source path также описывает Linux/WSL2 и PulseAudio.
- **Устройство / прошивка / транспорт:** Проверенные upstream сочетания: Digitakt mk1 OS 1.53, Digitone mk1 OS 1.43/1.44, Model:Cycles 1.13, Model:Samples 1.13; MIDI DIN/virtual ports, 48 kHz audio. Digitone II как поддержанный продукт не заявлен.
- **Связанные записи:** [граница применения к Digitone II](../../../docs/devices/digitone-ii/emulation.md), [dn2_firmware_explore](angellinares--dn2-firmware-explore.md), [elekloader](elekloader--elekloader.md)

## Полезные детали

- Firmware предоставляется пользователем; репозиторий запрещает включать firmware, extracted sections, snapshots и card images.
- GUI моделирует panel, display, keys, encoders и LEDs; headless console предназначена в том числе для CI custom firmware.
- Firmware Check проверяет container integrity, bootstrap, boot, scripted UI/audio и timing против baseline, но сам проект отдельно описывает пределы эмуляторного доказательства.
- Источники отмечаются как Documented, Measured или Inferred; это полезный шаблон evidence hygiene.
- Проект производен от m-dwyer/digikit. Сохранённые upstream-пути относятся к Digitakt II/Digitone II, но текущий digiemu README явно тестирует и предлагает только четыре mk1/Model устройства, а остальные продукты отклоняет.

## Ограничения и следующий шаг

Не использовать релиз digiemu как доказательство совместимости с Digitone II. Для DN2 основными источниками остаются dn2_firmware_explore/dnfw и его собственные emulator gates. Практически переносимы архитектура тестов, evidence labels и recovery boundary; перенос кода требует GPL-compatible продукта и аудита vendored Unicorn/QEMU patches.
