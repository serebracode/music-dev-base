---
id: "source-platforms-handheld-linux-trimui-resources"
title: "TrimUI Brick Resources"
url: "https://github.com/sydilaxe/Trimui-Brick-Resources"
source_type: "repository"
source_status: "unknown"
evidence: "primary"
verification: "documented"
checked: "2026-11-17"
version: "commit bac5585e3fc95728de7e35f4ba60a2710b687878 (проверено 2026-11-18)"
commit: "bac5585e3fc95728de7e35f4ba60a2710b687878"
license: "NOASSERTION"
license_status: "missing"
license_notes: "LICENSE в корне не найден 2026-11-18; использовать как reference, код/ассеты не переносить до выяснения условий конкретного файла."
reuse: "D"
devices: ["trimui-brick"]
topics: ["platforms","handheld-linux","arm64"]
monitor: [{"id":"github:sydilaxe/trimui-brick-resources","name":"GitHub: sydilaxe/Trimui-Brick-Resources","kind":"github","repo":"sydilaxe/Trimui-Brick-Resources","files":["README.md","CHANGELOG.md","LICENSE"],"order":65}]
software: [{"group":"handheld","order":90,"name":"TrimUI Brick Resources / brickio","role_ru":"device integration/scripts","role_en":"device integration/scripts","platform_ru":"TrimUI Brick","platform_en":"TrimUI Brick","reuse":"D","preview":{"status":"verified-external","source_url":"https://trimui.com/pages/trimui-brick","image_url":"https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&width=800","width":800,"height":800,"alt_ru":"TrimUI Brick","alt_en":"TrimUI Brick","rights":"Manufacturer image from the official product page; external link only, not stored in this repository."}}]
---
# TrimUI Brick Resources

## Полезные детали

Полезны описания brickio: прямой выбор audio devices, независимые USB input/output, 24-bit/float paths, MIDI hotplug, CPU/xrun/click/dropout monitoring, LEDs и стики Brick Pro. Эти возможности нужно проверять по конкретным файлам и на устройстве; наличие кода или документации не является device verification.

## Ограничения и следующий шаг

Перед практическим применением сверить текущую версию/commit, лицензию и результат на конкретной модели + OS build. Не копировать чужие code, firmware, binary, assets или документацию целиком без отдельного разрешения.

## Дополнение 2026-11-30: аппаратные интерфейсы

Проверен [docs/hardware.md](https://github.com/sydilaxe/Trimui-Brick-Resources/blob/bac5585e3fc95728de7e35f4ba60a2710b687878/docs/hardware.md) (тот же pinned commit). Описаны GPIO 227 (rumble), GPIO 243 (side switch), AXP2202 battery/charger, framebuffer blank, цветовая температура дисплея, thermal sysfs и USB roles. Для исследованного MustardOS Brick (kernel 4.9.191 #535, 2024-10-09) заявлены FunctionFS, mass storage, MTP и PTP gadget; kernel UAC1/UAC2 и MIDI gadget отсутствуют. Одно isochronous направление bind прошло, двунаправленное — нет; реальная передача audio не подтверждена. Vendor FunctionFS clock link — отдельный, работающий у автора протокол. Не переносить выводы на KNULLI или другой kernel без проверки. Подробнее: [аппаратный профиль](../../../docs/platforms/handheld-linux/trimui-brick-hardware-capabilities.md).
