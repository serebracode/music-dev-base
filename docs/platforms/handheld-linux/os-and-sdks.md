# ОС, SDK и матрица совместимости

Одна модель устройства может иметь Android, vendor Linux, mainline Linux-based distribution или специализированную систему. Их нельзя объединять в статус «поддерживается Linux».

| Слой | Что фиксировать | Пример границы |
| --- | --- | --- |
| устройство | модель, board revision, SoC, display/input | RG353V ≠ RG353VS |
| ОС / image | название, release/build, kernel, boot source | ArkOS ≠ dArkOS ≠ ROCKNIX |
| audio stack | ALSA card/PCM/mixer или Android AudioRecord route | Android recorder ≠ Linux `arecord` |
| SDK / toolchain | API, ABI, sysroot, compiler, package constraints | Android NDK ≠ ARM64 Linux rootfs |
| приложение | commit/release, dependencies, target и тест | приложение для Brick ≠ target RG353V |

## Android

Android полезен как независимый контрольный путь hardware audio. Для разработки нужно фиксировать Android release, API level, application, `AudioRecord`/`MediaRecorder` configuration и фактически выбранное input device. Android может переключить input/format/preprocessing при конкурентной записи, поэтому результат recorder не переносится на Linux.

## Linux distributions

- **ROCKNIX:** documented mainline-Linux platform for RG353 family; target image/release и ALSA state обязательны в отчёте.
- **ArkOS / dArkOS:** собственные OS/project layers. dArkOS vendor-driver controls не объявляются controls ArkOS/ROCKNIX без проверки на устройстве.
- **KNULLI:** отдельная target-система, особенно важная для TrimUI Brick. Её образ нужно брать строго для указанной модели; документация прямо запрещает использовать image другого устройства.
- **Nerves:** пример специализированной системы для RG40XX V; USB-gadget SSH там не становится методом deploy для соседних устройств.

Подробная проверенная карта именно для **обычного TrimUI Brick**: [TortOS, plastron, ChaOS, spruceOS/oakMOSS, microSD и eMMC](trimui-brick-os-and-emmc.md). Эти системы нельзя обозначать одной общей строкой «Linux»: различаются базовая ОС, frontend, SDK, способ загрузки и лицензия.

## Программные примеры

ChooChooTracker, GrainBrick, ECHOFIELD, TrackWerk и Pocket Synth — не «совместимые приложения», а examples с разными доказательствами: исходники, заявленные targets, лицензии и hardware reports. Перед переносом создать matrix `device × OS build × app commit × audio input/output × result`.

Источник: [Android audio input](../../../sources/platforms/handheld-linux/android--audio-input.md), [ALSA](../../../sources/platforms/handheld-linux/linux--alsa-pcm.md), [KNULLI devices](../../../sources/platforms/handheld-linux/knulli--supported-devices.md), [ArkOS wiki](../../../sources/platforms/handheld-linux/arkos--wiki.md).

## SDK и системные пути

| Путь | Подтверждено | Граница |
| --- | --- | --- |
| Handkit | MIT, reproducible ARM64 toolchain, SDL3, packaging; Brick Pro/NextUI tested | обычный Brick и Anbernic H700 targets в README помечены untested; ArkOS требует другой glibc baseline |
| TortOS / Buildroot | реальный минимальный OS path и installer для Brick | installer и OS — разные артефакты; package licences и exact release проверять отдельно |
| TurboRelic / Yocto | глубокая RG353V system work и public audio configs | Reddit report не заменяет pinned repository evidence |
| stock/NextUI application | приложения могут поставляться без новой ОС | runtime, bundled libasound, ABI и launcher behaviour принадлежат exact firmware |

Для первого музыкального прототипа предпочтителен application-level route с reproducible toolchain. Собственная OS оправдана только когда требуются контролируемые boot, drivers, scheduling или appliance behaviour.
