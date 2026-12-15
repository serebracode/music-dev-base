---
id: "source-reverse-engineering-refirmlabs-binwalk"
title: "ReFirmLabs/binwalk"
url: "https://github.com/ReFirmLabs/binwalk"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-15"
version: "Binwalk v3 (Rust rewrite)"
commit: null
verification_ref: "README and LICENSE reviewed"
license: "MIT"
license_status: "verified"
license_notes: "Repository code is MIT; verify dependencies and signatures separately."
reuse: "A"
devices: []
topics: ["firmware","reverse-engineering","binary-analysis","extraction","entropy","rust"]
monitor: [{"id":"github:ReFirmLabs/binwalk","name":"GitHub: ReFirmLabs/binwalk","kind":"github","repo":"ReFirmLabs/binwalk","files":["README.md","LICENSE","Cargo.toml"],"order":521}]
software: [{"order":321,"group":"firmware-analysis","order":1,"name":"Binwalk v3","role_ru":"идентификация, извлечение и entropy-анализ вложенных данных прошивки","role_en":"firmware embedded-data identification, extraction and entropy analysis","summary_ru":"Rust-инструмент для сигнатурного поиска и извлечения файлов/данных из образов прошивок; entropy помогает находить сжатые или зашифрованные области. MIT, пригоден как CLI/library donor.","summary_en":"Rust tool for signature scanning and extracting files/data from firmware images; entropy analysis helps locate compressed or encrypted regions. MIT-licensed and usable as a CLI/library donor.","platform_ru":"macOS/Linux/Windows через Rust, Cargo или Docker","platform_en":"macOS/Linux/Windows via Rust, Cargo or Docker","reuse":"A","preview":{"status":"verified-external","source_url":"https://github.com/ReFirmLabs/binwalk#readme","image_url":"https://raw.githubusercontent.com/ReFirmLabs/binwalk/master/images/binwalk_animated.svg","alt_ru":"Анимация Binwalk v3","alt_en":"Binwalk v3 animation","rights":"External source preview only; not stored in this repository.","order":522}}]
---

# ReFirmLabs/binwalk

Binwalk v3 — переписанный на Rust инструмент анализа образов прошивок. Находит встроенные файловые системы, архивы и другие сигнатуры, умеет извлекать данные и строить entropy-представления для поиска сжатых или потенциально зашифрованных областей. Может использоваться как CLI или Rust library.

## Для базы

Полезен как первый проход перед дизассемблированием: определить структуру образа, границы компонентов, компрессию и неизвестные участки. Результат нужно сохранять вместе с SHA-256 исходного образа и версией Binwalk; автоматическое извлечение не считать доказательством формата.

## Ограничения

MIT относится к Binwalk; подписи, extracted firmware и зависимости имеют собственные условия. Не запускать извлечённые бинарники на основной системе.
