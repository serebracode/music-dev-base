---
id: "source-platforms-handheld-linux-spruceos-repo"
title: "spruceOS"
url: "https://github.com/spruceUI/spruceOS"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-21"
version: "v4.6.0 (2026-11-07)"
commit: null
verification_ref: null
license: "LicenseRef-Custom-NonCommercial"
license_status: "custom"
license_notes: "Repository LICENSE declares CC BY-NC 4.0 with additional custom commercial-permission and attribution clauses. Commercial use requires written permission from spruceUI; bundled third-party programs retain their own terms. Not a permissive open-source license."
reuse: "C"
devices: ["trimui-brick","trimui-brick-pro"]
topics: ["platforms","trimui-brick","handheld-linux","operating-system","sd-boot","emmc-research"]
monitor: []
software: [{"group":"handheld","order":102,"name":"spruceOS","role_ru":"Python/PyUI интерфейс, сервисы и приложения для Linux-базы oakMOSS","role_en":"Python/PyUI frontend, services and apps running on oakMOSS base Linux","platform_ru":"TrimUI Brick (через oakMOSS) и другие handheld","platform_en":"TrimUI Brick (via oakMOSS) and other handhelds","reuse":"C","preview":{"status":"verified-external","source_url":"https://github.com/spruceUI/spruceOS#readme","image_url":"https://raw.githubusercontent.com/spruceUI/spruceOS/HEAD/App/BootLogo/Imgs/GBA%20Health%20Safety%20720x480.png","width":720,"height":480,"alt_ru":"Загрузочный экран spruceOS с предупреждением о здоровье и безопасности","alt_en":"spruceOS boot screen with the health and safety warning","rights":"External source preview only; not stored in this repository."}}]
---

# spruceOS

## Проверенное по источнику

**spruceOS v4.6.0 (7 ноября 2026)** добавила официально заявленную поддержку **обычного TrimUI Brick через oakMOSS**. Это прежде всего пользовательская среда: **Python/PyUI**, игры, настройки, приложения, игровые сохранения, PortMaster, SSH/SFTP, Samba, Syncthing и OTA. Поддержка распространяется и на другие семейства handheld; **нельзя переносить её на Brick Pro автоматически**.

В архитектуре Brick spruceOS — **frontend/userland поверх oakMOSS**, а не самостоятельный загрузчик, kernel или образ внутренней eMMC. Для Brick базовая система oakMOSS загружается с microSD и оставляет заводскую eMMC нетронутой. Извлечение карты возвращает заводскую прошивку.

## Ограничения для собственной музыкальной ОС

Запуск возможен как user application или PortMaster port, но готовность USB audio capture, MIDI или низкой задержки музыкального callback не подтверждена. Код самого spruceOS имеет **некоммерческие ограничения**: LICENSE формулирует CC BY-NC 4.0 и дополнительные условия с письменным разрешением на коммерческое использование. Это не MIT/BSD и не подходит для бесконтрольного включения в коммерческую прошивку.

Мониторинг GitHub репозитория **уже существует** в [spruceOS issue #1616](spruceos--issue-1616-audio-noise.md); отдельный одинаковый monitor здесь сознательно не создаётся.

## Сверка

[README](https://github.com/spruceUI/spruceOS) · [v4.6.0 release](https://github.com/spruceUI/spruceOS/releases/tag/v4.6.0) · [LICENSE](https://github.com/spruceUI/spruceOS/blob/Development/LICENSE). Статус — documented, не device-verified.
