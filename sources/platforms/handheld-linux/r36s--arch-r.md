---
id: "source-platforms-handheld-linux-r36s-arch-r"
title: "Arch R"
url: "https://github.com/archr-linux/Arch-R"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-20"
version: null
commit: null
verification_ref: "blob:0ecd281cf93a8b586130e061268a81013f1f4565"
license: "LicenseRef-Mixed"
license_status: "mixed"
license_notes: "Repository scripts and derived components have separate terms; audit files and bundled assets before reuse."
reuse: "C"
devices: ["r36s"]
topics: ["platforms","handheld-linux","operating-system","arm64"]
monitor: [{"id":"github:archr-linux/arch-r","name":"GitHub: archr-linux/Arch-R","kind":"github","repo":"archr-linux/Arch-R","files":["README.md","LICENSE"],"order":147}]
software: [{"group":"handheld","order":93,"name":"Arch R","role_ru":"ОС и build tooling","role_en":"OS and build tooling","platform_ru":"R36S / Arch Linux ARM","platform_en":"R36S / Arch Linux ARM","reuse":"C","preview":{"status":"verified-external","source_url":"https://github.com/archr-linux/Arch-R#readme","image_url":"https://raw.githubusercontent.com/archr-linux/Arch-R/HEAD/distributions/ArchR/splash/splash-1080.png","width":1920,"height":1080,"alt_ru":"Загрузочный логотип Arch R","alt_en":"Arch R boot logo","rights":"External source preview only; not stored in this repository."}}]
---
# Arch R

Arch Linux ARM environment for R36S-class devices. The documentation describes a current kernel, systemd/pacman, board detection and separate panel overlays. It is a development target, not evidence that every board, USB device or audio route works.

## Boundary

Select an image for the exact board and panel, then independently record ALSA, SDL and MIDI behaviour. Do not copy an image or its components solely because the repository is available.
