# BrickWorld GitHub repository

- **URL:** https://github.com/brickworldhub/brickworldhub.github.io
- **Автор / организация:** BrickWorld / Alessandro Pietrosanti
- **Тип:** GitHub repository, source code and website
- **Раздел и теги:** TrimUI Brick, KNULLI, Python, Pygame, NumPy, C, ALSA, MIDI, GPL-3.0
- **Задача:** проверить, существует ли за сайтом реальный открытый код, и зафиксировать пригодные для изучения приложения и DSP-архитектуру.
- **Краткое содержание:** репозиторий содержит сайт, installable ZIPs, manuals и исходники пяти приложений: BrickSampler 2.0.0, BrickLooper 1.5.0, BrickTape 1.1.0, BrickFX 1.0.0 и BrickAmbientFX 1.0.0. UI написан на Python/Pygame/NumPy, real-time audio engines — на C с ALSA; build scripts собирают AArch64 libraries через Zig.
- **Статус знаний:** по исходникам и README; не запускалось
- **Доступность:** публичный репозиторий
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** через GitHub API проверены metadata, LICENSE, README, src/README.md, каталоги приложений и их README; исходный код и binaries не запускались.
- **Версия / tag / commit:** default branch main; на момент проверки head d1dc370f5f4f43bac48bd5a407ad76b2e296698e; GitHub Releases отсутствуют, версии публикуются как ZIPs и исходники в репозитории/на сайте.
- **Лицензия / условия:** repository license GPL-3.0; отдельные app README указывают GPL-3.0 или GPL-3.0-or-later. Bundled NumPy и fonts сохраняют собственные лицензии; проверять конкретный каталог/ZIP перед переиспользованием.
- **Язык / платформы / зависимости:** Python, Pygame, NumPy, native C, ALSA; AArch64/KNULLI на Original TrimUI Brick; часть приложений имеет Linux desktop test mode.
- **Устройство / прошивка / транспорт:** Original TrimUI Brick, KNULLI Scarab; built-in mic, class-compliant USB audio и USB MIDI зависят от приложения.
- **Связанные записи:** [сайт](brickworld--site.md), [примеры по платформам](../../../docs/software-examples/README.md), [приложения и переносимость](../../../docs/platforms/handheld-linux/apps-and-porting.md)

## Что особенно полезно для разработки

- явное разделение UI/control process и real-time C audio thread;
- ALSA capture/output и clock-drift correction между USB device и codec;
- физическая навигация, MIDI Learn/Clock, project/state files;
- desktop test path для части приложений;
- пять разных продуктовых форм вокруг одного hardware/runtime слоя.

## Ограничения и следующий шаг

Это молодой проект, а не доказательство долговременной стабильности. Заявления о latency, no-dropout и hardware behavior принадлежат авторской документации; для нашей базы они остаются «по документации» до воспроизводимого теста. Не переносить compatibility на RG353V, RG40XXV или другую ОС без отдельной проверки.
