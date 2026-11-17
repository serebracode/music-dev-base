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

## Программные примеры

ChooChooTracker, GrainBrick, ECHOFIELD, TrackWerk и Pocket Synth — не «совместимые приложения», а examples с разными доказательствами: исходники, заявленные targets, лицензии и hardware reports. Перед переносом создать matrix `device × OS build × app commit × audio input/output × result`.

Источник: [Android audio input](../../../sources/platforms/handheld-linux/android--audio-input.md), [ALSA](../../../sources/platforms/handheld-linux/linux--alsa-pcm.md), [KNULLI devices](../../../sources/platforms/handheld-linux/knulli--supported-devices.md), [ArkOS wiki](../../../sources/platforms/handheld-linux/arkos--wiki.md).
