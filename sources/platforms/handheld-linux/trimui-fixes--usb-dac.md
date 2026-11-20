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
software: [{"group":"handheld","order":91,"name":"trimui-fixes","role_ru":"USB audio routing scripts","role_en":"USB audio routing scripts","platform_ru":"TrimUI Brick","platform_en":"TrimUI Brick","reuse":"D"}]
---
# trimui-fixes: NextUI USB DAC routing

## Полезные детали

Сведения из этой карточки используются только в пределах указанного источника, модели, OS/build и метода проверки.

## Ограничения и следующий шаг

Нужна независимая проверка exact NextUI build и DAC; card-id selection должен исключать MIDI-only/capture-only devices.
