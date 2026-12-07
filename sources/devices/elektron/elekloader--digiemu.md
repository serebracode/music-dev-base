---
id: "source-devices-elektron-elekloader-digiemu"
title: "elekloader/digiemu"
url: "https://github.com/elekloader/digiemu"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-19"
version: "6f2d619fd1bc9579a62868688fc6bdd1dcf844db"
commit: "6f2d619fd1bc9579a62868688fc6bdd1dcf844db"
license: "LicenseRef-Proprietary"
license_status: "custom"
license_notes: "README заявляет GPL-2.0-or-later; корневой LICENSE содержит текст GPL-2.0. Copyleft-код, не permissive donor для закрытого продукта. Лицензия проекта не распространяется на пользовательскую firmware Elektron."
reuse: "B"
devices: []
topics: ["devices","elektron","firmware-emulation","coldfire","sharc","unicorn","midi","audio"]
monitor: [{"id":"github:elekloader/digiemu","name":"GitHub: elekloader/digiemu","kind":"github","repo":"elekloader/digiemu","files":["README.md","LICENSE","docs/STATUS.md","docs/FIRMWARE-CHECK.md","DIGITONE-MK1.md","MODELS.md","docs/UPSTREAM-README.md","docs/FINDINGS.md","docs/TOOLS.md","pyproject.toml"],"order":141}]
software: [{"group":"elektron","order":31,"name":"digiemu","role_ru":"firmware emulator/headless checker","role_en":"firmware emulator/headless checker","platform_ru":"Digitakt/Digitone mk1, Models","platform_en":"Digitakt/Digitone mk1, Models","reuse":"B","preview":{"status":"verified-external","source_url":"https://commons.wikimedia.org/wiki/File:Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_(2017-01-19_14.12.52_by_Pete_Brown_@_Flickr_32038286460).jpg","image_url":"https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_%282017-01-19_14.12.52_by_Pete_Brown_%40_Flickr_32038286460%29.jpg/960px-Elektron_Digitakt_exhibited_in_showcase_-_angled_left_-_2017_NAMM_Show_%282017-01-19_14.12.52_by_Pete_Brown_%40_Flickr_32038286460%29.jpg","width":960,"height":640,"alt_ru":"Elektron Digitakt на выставке NAMM 2017","alt_en":"Elektron Digitakt at the 2017 NAMM Show","rights":"CC BY 2.0, Pete Brown, via Wikimedia Commons; external link only, not stored in this repository."}}]
---
# elekloader/digiemu

## Полезные детали

- Firmware предоставляется пользователем; репозиторий запрещает включать firmware, extracted sections, snapshots и card images.
- GUI моделирует panel, display, keys, encoders и LEDs; headless console предназначена в том числе для CI custom firmware.
- Firmware Check проверяет container integrity, bootstrap, boot, scripted UI/audio и timing против baseline, но сам проект отдельно описывает пределы эмуляторного доказательства.
- Источники отмечаются как Documented, Measured или Inferred; это полезный шаблон evidence hygiene.
- Проект производен от m-dwyer/digikit. Сохранённые upstream-пути относятся к Digitakt II/Digitone II, но текущий digiemu README явно тестирует и предлагает только четыре mk1/Model устройства, а остальные продукты отклоняет.

## Ограничения и следующий шаг

Не использовать релиз digiemu как доказательство совместимости с Digitone II. Для DN2 основными источниками остаются dn2_firmware_explore/dnfw и его собственные emulator gates. Практически переносимы архитектура тестов, evidence labels и recovery boundary; перенос кода требует GPL-compatible продукта и аудита vendored Unicorn/QEMU patches.
