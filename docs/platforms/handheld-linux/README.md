# Портативные Linux-платформы для музыкального ПО

[RU](README.md) | [EN](README.en.md)

Это раздел **платформ разработки**, а не каталог игровых консолей. Общий слой: ARM64 Linux, ALSA, SDL, input abstraction, кросс-сборка, доставка приложения, малый экран, питание и ограничения CPU. Профили устройств фиксируют только то, что доказано для конкретной модели и версии ОС.

## Материалы

- [TrimUI Brick: аппаратные возможности, датчики и план диагностики](trimui-brick-hardware-capabilities.md)

- [R36S: профиль экспериментальной музыкальной платформы](r36s.md)
- [R36S: Linux, toolchains и доставка приложений](r36s-development.md)
- [R36S: аппаратные ревизии, клоны и DTB](r36s-hardware-variants.md)
- [R36S: открытое музыкальное ПО](r36s-open-music.md)
- [R36S: план аппаратной проверки](r36s-validation.md)
- [R36S и соседние handheld-платформы](r36s-comparison.md)
- [TrimUI Brick / Brick Pro: рабочая база для музыкального приложения](trimui-brick-development.md)
- [TrimUI Brick: TortOS, plastron, ChaOS, spruceOS/oakMOSS и внутренняя eMMC](trimui-brick-os-and-emmc.md)
- [RG353V: профиль и границы доказательств](rg353v.md)
- [RG353V: микрофон и плата](hardware-forensics.md)
- [ОС, SDK и матрица совместимости](os-and-sdks.md)
- [Аудиоввод и firmware](audio-and-firmware.md)
- [Протокол проверки встроенного микрофона](mic-validation.md)
- [Приложения, UI и переносимость](apps-and-porting.md)
- [Права и безопасное переиспользование](rights-and-reuse.md)
- [Источники handheld-платформ](../../../sources/platforms/handheld-linux/README.md)

## Граница между общим и частным

Общими могут быть toolchain, SDL/ALSA, 640×480 UI-приёмы и цикл deploy/test. Не общими: конкретная аудиокарта, микрофонная распиновка, mixer control, Linux distribution, input map, ABI и энергопрофиль. Результат на TrimUI Brick, R36S или RG40XX V не доказывает тот же результат на RG353V.

## Статус RG353V

Исходники ядра и OS-проектов подтверждают драйверный путь RK817/ALSA и конфигурационный выбор microphone path. Автор ChooChooTracker сообщил об успешной записи голоса на RG353V / ArkOS-based 4.19.172 после включения Main Mic. Независимый WAV-тест, reboot persistence, quality и переносимость на другие images остаются открытыми.

## Статус TrimUI Brick / Brick Pro

Рабочая карта теперь разделяет приложение, SDK, OS и hardware evidence. Для нового проекта начните с [базы разработки TrimUI](trimui-brick-development.md): там собраны audio/MIDI enumeration, failure cases, доноры, UI-паттерны и программа device tests. Критические открытые вопросы — Brick Pro Wi-Fi stability, точная USB Audio matrix, live/MIDI latency и лицензии нескольких promising repositories.

