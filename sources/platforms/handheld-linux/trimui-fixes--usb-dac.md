---
id: "source-platforms-handheld-linux-trimui-fixes-usb-dac"
title: "trimui-fixes: NextUI USB DAC routing"
url: "https://github.com/jaezdev/trimui-fixes"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-18"
version: "commit fa01c71ce99f26c0a861bd45ce76fc216b742bd9"
commit: "fa01c71ce99f26c0a861bd45ce76fc216b742bd9"
license: "NOASSERTION"
license_status: "missing"
license_notes: "LICENSE в корне не найден 2026-11-18; не копировать реализацию без разрешения"
reuse: "D"
devices: ["trimui-brick"]
topics: ["platforms","trimui-brick","nextui","alsa","sdl","usb-dac"]
monitor: [{"id":"github:jaezdev/trimui-fixes","name":"GitHub: jaezdev/trimui-fixes","kind":"github","repo":"jaezdev/trimui-fixes","files":["README.md","CHANGELOG.md","LICENSE"],"order":90}]
software: [{"group":"handheld","order":91,"name":"trimui-fixes","role_ru":"USB audio routing scripts","role_en":"USB audio routing scripts","platform_ru":"TrimUI Brick","platform_en":"TrimUI Brick","reuse":"D","preview":{"status":"verified-external","source_url":"https://trimui.com/pages/trimui-brick","image_url":"https://trimui.com/cdn/shop/files/EN_TRIMUI_BRICK_01.png?v=1730202877&width=800","width":800,"height":800,"alt_ru":"TrimUI Brick","alt_en":"TrimUI Brick","rights":"Manufacturer image from the official product page; external link only, not stored in this repository."}}]
---
# trimui-fixes: NextUI USB DAC routing

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Нужна независимая проверка exact NextUI build и DAC; card-id selection должен исключать MIDI-only/capture-only devices.
