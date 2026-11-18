# Права и безопасное переиспользование

В базу перенесены собственные выводы, источники и тест-план из предоставленного исследовательского пакета. Не перенесены firmware images, закрытые приложения, чужой код, PDF, бинарники, ассеты и полные тексты сторонних страниц.

- GrainBrick: источник описывает закрытое приложение — хранить ссылку и результат собственных тестов, не зеркалировать.
- ECHOFIELD и Pocket Synth: наличие MIT нужно сверять с актуальным LICENSE и notices зависимостей перед импортом кода.
- TrackWerk: GPL-3.0-or-later требует отдельной оценки обязательств для производной работы и распространения.
- Linux/DTS/dArkOS: проверять SPDX/NOTICE для **конкретного файла**, а не выводить условия из названия репозитория.
- Документация, Reddit, изображения, firmware, samples и fonts имеют самостоятельные условия.

Это техническая инвентаризация рисков, не юридическая консультация.

## Новые проекты

- Handkit: MIT на проверенном commit; перспективный permissive SDK donor.
- EUCLIDTRACK, M8Tape, trimui-fixes, MinUI-Zero и TrimUI Brick Resources: root LICENSE не найден при проверке 2026-11-18 либо не подтверждён карточкой. Использовать как reference; код не переносить до явных условий.
- PolyBrik: mixed/conditional. Individual source components могут быть MIT-подобными, но integrated Tracker имеет ограничение commercial clone, precompiled synth/DSP archives — отдельные proprietary terms, samples/presets/dependencies — отдельные лицензии.
- TortOS Installer: GPL-3.0-or-later; это не автоматически лицензия всех компонентов самой OS.
- Reddit/issues: evidence и discovery, но не разрешение на копирование текста, кода или assets.
