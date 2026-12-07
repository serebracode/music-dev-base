---
id: "source-platforms-handheld-linux-plastron-repo"
title: "plastron"
url: "https://github.com/ericreinsmidt/plastron"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-21"
version: "main; checked 2026-11-21"
commit: null
verification_ref: null
license: "GPL-3.0-or-later"
license_status: "mixed"
license_notes: "Project-authored files GPL-3.0-or-later; Linux/U-Boot components have inherited terms, and the Brick build requires proprietary PowerVR GE8300 libraries and XR829 firmware not included in repository."
reuse: "B"
devices: ["trimui-brick","trimui-brick-hammer"]
topics: ["platforms","trimui-brick","handheld-linux","operating-system","sd-boot","emmc-research"]
monitor: [{"id":"github:ericreinsmidt/plastron","name":"GitHub: ericreinsmidt/plastron","kind":"github","repo":"ericreinsmidt/plastron","files":["README.md","LICENSE"],"order":162}]
software: [{"group":"handheld","order":100,"name":"plastron","role_ru":"Buildroot Linux: загрузчик, ядро, аппаратная база TortOS и ChaOS","role_en":"Buildroot Linux base: bootloader, kernel and hardware support for TortOS/ChaOS","platform_ru":"TrimUI Brick / Brick Hammer / GKD Pixel 2","platform_en":"TrimUI Brick / Brick Hammer / GKD Pixel 2","reuse":"B","preview":{"status":"verified-external","source_url":"https://github.com/ericreinsmidt/plastron#readme","image_url":"https://raw.githubusercontent.com/ericreinsmidt/plastron/HEAD/docs/plastron-card.png","width":1280,"height":640,"alt_ru":"Логотип plastron: A minimal Linux for handhelds","alt_en":"plastron logo: A minimal Linux for handhelds","rights":"External source preview only; not stored in this repository."}}]
---

# plastron

## Проверенное по источнику

Минимальная Linux-система, созданная как основа **TortOS**; **ChaOS** также использует эту архитектуру. Для обычного TrimUI Brick применяется **Allwinner Linux 4.9.191** (vendor-derived kernel), собственные патчи и загрузчик U-Boot, сборка через **Buildroot/Docker**. По утверждению автора, интерфейс TortOS на Brick появляется приблизительно через **1,9 с** после включения.

Указана поддержка дисплея PowerVR GE8300 (через закрытые библиотеки), ALSA playback и jack switching, кнопок, питания, Wi-Fi и Bluetooth на XR829. Никакая из этих функций автоматически не доказывает USB MIDI, USB Audio capture или минимальную музыкальную задержку.

Образ запускается **с microSD**, а внутреннюю **eMMC не переписывает**. В release-сборке SSH-сервер не запускается; для developer build автор описывает помещение своего `authorized_keys` до сборки, затем SSH через USB networking. Никакого `apt` или Debian userspace по умолчанию нет.

## Для проекта собственной музыкальной прошивки

Потенциальная основа для минимальной appliance-ОС: заменить игровой frontend собственным аудиоприложением, дополнить сборку ALSA, записью, диагностикой и MIDI, измерить задержки. Процесс замены **внутренней eMMC** отдельно не реализован и требует backup, boot-chain research и проверенного recovery. Сторонние компоненты и закрытые blobs нельзя автоматически перелицензировать под GPL.

## Сверка

[README](https://github.com/ericreinsmidt/plastron) · [third-party notes](https://github.com/ericreinsmidt/plastron/blob/main/THIRD-PARTY.md). Статус — documented, не device-verified.
