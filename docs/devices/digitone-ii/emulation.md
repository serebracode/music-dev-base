# Эмуляция firmware: digiemu и граница Digitone II

[RU](emulation.md) | [EN](emulation.en.md)

Проверено: 2026-11-19. Источник: [elekloader/digiemu](../../../sources/devices/elektron/elekloader--digiemu.md), commit `6f2d619fd1bc9579a62868688fc6bdd1dcf844db`.

## Что подтверждено

digiemu — полноценный emulator для:

- Digitakt mk1 OS 1.53;
- Digitone mk1 OS 1.43 и 1.44;
- Model:Cycles OS 1.13;
- Model:Samples OS 1.13.

Он загружает пользовательский .syx, эмулирует ColdFire, panel/display, +Drive, MIDI и живое 48 kHz audio. Для Digitone mk1 второй эмулируемый CPU выполняет собственный FM voice engine firmware. Firmware Elektron и производные snapshots в репозитории не хранятся.

## Почему это важно для разработки

- headless session и console подходят как образец CI для firmware;
- Firmware Check сравнивает custom и stock builds, container/bootstrap, boot, screen/audio и timing;
- технические заметки разделяют Documented, Measured и Inferred;
- native timing и patched Unicorn показывают, где обычной instruction emulation недостаточно;
- UI, audio, MIDI и storage проверяются слоями, а emulator pass не называется hardware verification.

## Граница Digitone II

Текущий продукт digiemu **не заявляет Digitone II как поддержанное устройство**. README говорит, что проект производен от `m-dwyer/digikit`, чьи upstream-пути Digitakt II/Digitone II сохранены, но опубликованные и проверенные конфигурации digiemu относятся к mk1/Model устройствам. Другие Elektron products текущий frontend распознаёт и отклоняет.

Поэтому:

- для DN2 container, mods и build gates использовать [dn2_firmware_explore](firmware-development.md);
- digiemu использовать как архитектурный и методологический reference;
- не переносить адреса, symbols, timings или результаты Digitone mk1 на Digitone II;
- любой DN2 emulator result должен фиксировать exact OS image, commit и test gate отдельно.

## Лицензия и данные

Код заявлен как GPL-2.0-or-later; это copyleft donor только для совместимого открытого продукта. Firmware пользователя остаётся собственностью Elektron и не должна попадать в базу, CI artifacts или публичные fixtures.

[Карточка источника](../../../sources/devices/elektron/elekloader--digiemu.md)

## Уточнение: отдельный digikit доступен

2026-11-19: прежний m-dwyer/digikit перенаправляет в [ElekLabs/digikit](../../../sources/devices/elektron/eleklabs--digikit.md). На проверенной ревизии документация явно включает DN2 1.12. Хеш официального SYX совпал с указанным в проекте. Локальный stock 1.12 boot/render теперь проверен: [18 кадров шести серий](display-atlas-1.12.md); аудио и hardware не проверены. Ограничения digiemu выше не означают отсутствия пути эмуляции DN2. [Доказательства и границы проверки](display-grammar.md).
