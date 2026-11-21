# TrimUI Brick: современные ОС, microSD и замена внутренней eMMC

Проверено по первичным GitHub-источникам: **2026-11-21**. Устройство: **обычный TrimUI Brick / Allwinner A133P**, не Brick Pro, не Anbernic RG35XX. `documented` означает проверку документации, **не** самостоятельную проверку на железе.

## Три разных уровня

1. **Внутренняя заводская прошивка** находится в eMMC. Официальное обновление меняет содержимое eMMC; сама возможность прошить заводскую ОС **не доказывает** наличие совместимого установщика сторонней ОС.
2. **Отдельный Linux с microSD** может иметь собственные загрузчик, ядро, rootfs и интерфейс. Карта запускается вместо встроенной системы; извлечение карты возвращает заводскую загрузку.
3. **Linux-приложение, frontend или chroot** не равно полной замене ОС: его работа зависит от host kernel и способа запуска.

## Матрица ОС

| Проект | Что именно | Подтверждённый запуск на обычном Brick | Замена eMMC | Пакетный менеджер | Лицензия / reuse |
| --- | --- | --- | --- | --- | --- |
| [TortOS](../../../sources/platforms/handheld-linux/tortos--repo.md) 2.2.1 | Игровой frontend + [plastron](../../../sources/platforms/handheld-linux/plastron--repo.md) | Полный образ **microSD**; авторский device test | **Нет готового установщика** | Не `apt` | GPL-3.0-or-later, третьи стороны отдельно (B) |
| [plastron](../../../sources/platforms/handheld-linux/plastron--repo.md) | Buildroot, U-Boot, ядро, rootfs | Полный минимальный Linux **microSD** | **Нет готового установщика** | Buildroot при пересборке, не `apt` | GPL-3.0-or-later + vendor blobs (B для собственного кода) |
| [ChaOS](../../../sources/platforms/handheld-linux/chaos--repo.md) 2.7.5 | TortOS fork + PortMaster/PICO-8/сервисы | Полный образ **microSD**; релиз для Brick | **Нет готового установщика** | PortMaster, не `apt` | GPL-3.0-or-later; noncommercial cores (B для кода) |
| [oakMOSS](../../../sources/platforms/handheld-linux/oakmoss--repo.md) 0.7.0-beta.1 | Минимальная Linux-основа под spruceOS | **microSD**, beta протестирована автором на **одном Brick** | **Запланирован per-model `awimg`; не сделан** | В base нет штатного `apt` | CC BY-NC 4.0 + смешанные третьи стороны (C) |
| [spruceOS](../../../sources/platforms/handheld-linux/spruceos--repo.md) 4.6.0 | Python/PyUI frontend, приложения и инструменты | Поверх **oakMOSS** с microSD | **Нет** | Приложения/PortMaster, не Debian `apt` | Некоммерческий custom/CC BY-NC 4.0 (C) |

**Не путать зависимости:** spruceOS ≠ oakMOSS; TortOS ≠ plastron; ChaOS — fork TortOS. Чистая TortOS штатно не даёт PortMaster, ChaOS его добавляет. Наличие PortMaster не делает автоматически совместимым каждый музыкальный port.

## Именно eMMC: что известно

В oakMOSS [документировано](https://github.com/spruceUI/oakMOSS/blob/main/docs/trimui.md), что на Brick внутренняя eMMC — `/dev/mmcblk0`, microSD — `/dev/mmcblk1`. Для загрузки с карты сохраняются исходные компоненты boot chain TrimUI. Перечислены пути восстановления через штатный awimg updater, USB efex и Boot-ROM FEL, однако **проверенной процедуры установки альтернативной ОС в eMMC нет**.

В документации oakMOSS явно записано: `The eMMC install (a per-model awimg), only after the card works` в разделе **Not done yet**. Указание `eMMC install` — инженерный план, а не release feature.

Прежде чем заменять внутреннюю систему, необходимы:
- полный backup eMMC (включая загрузочные области и таблицу разделов), доказанная проверка образа;
- исследование vendor `awimg` и стратегии сохранения загрузочной цепочки / recovery;
- работающий и диагностируемый Linux **с карты** с точно тем же hardware revision;
- проверенный способ восстановления после испорченного kernel/rootfs/bootloader;
- тесты питания, зарядки, кнопок, аудио, Wi-Fi/BT и долгой нагрузки.

Запись произвольного SD-образа во внутреннюю eMMC **не является** процедурой установки. Без проверки `boot0`, layout и recovery можно получить не загружающееся устройство.

## Для собственной музыкальной прошивки

**plastron / Buildroot** — наиболее прямой кандидат на минимальную ОС с собственным запуском синтезатора, семплера или трекера. **oakMOSS** — наиболее предметный источник по загрузочной цепочке TrimUI, сохранению штатных компонентов и будущему `awimg`-установщику. **ChaOS** удобнее как площадка проверки готовых PortMaster-портов; **spruceOS** — как пользовательский интерфейс и системные инструменты с существенными некоммерческими лицензионными ограничениями.

Текущие данные **не подтверждают** надёжный USB audio capture, MIDI-to-sound latency и portable low-latency ALSA routing на перечисленных ОС. Каждую пару `device × OS image × app × output/capture/MIDI` проверять отдельно.

Дополнительно: [общая база TrimUI](trimui-brick-development.md), [ОС и SDK](os-and-sdks.md), [источники](../../../sources/platforms/handheld-linux/README.md). Уже существующие карточки **TortOS Installer**, **KNULLI** и **Arch R** повторно не создавались.
