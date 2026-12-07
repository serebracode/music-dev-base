---
id: "source-platforms-handheld-linux-r36s-programming"
title: "Programming the R36S — dov"
url: "https://github.com/dov/r36s-programming"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-11-20"
version: null
commit: null
verification_ref: "blob:7cf72922e4779d80ec64e76b62eca01428340c81"
license: "BSD-2-Clause"
license_status: "verified"
license_notes: "Check third-party components and board-image files separately."
reuse: "A"
devices: ["r36s"]
topics: ["platforms","handheld-linux","sdl","alsa","development"]
monitor: [{"id":"github:dov/r36s-programming","name":"GitHub: dov/r36s-programming","kind":"github","repo":"dov/r36s-programming","files":["README.md","LICENSE"],"order":153}]
software: [{"group":"handheld","order":97,"name":"Programming the R36S","role_ru":"руководство и примеры SDL2/ALSA","role_en":"SDL2/ALSA tutorial and examples","platform_ru":"R36S / ArkOS-подобный Linux","platform_en":"R36S / ArkOS-like Linux","reuse":"A","preview":{"status":"verified-external","source_url":"https://github.com/dov/r36s-programming#readme","image_url":"https://raw.githubusercontent.com/dov/r36s-programming/HEAD/images/sdl-screenshot.png","width":640,"height":480,"alt_ru":"SDL-пример на R36S","alt_en":"SDL example on R36S","rights":"External source preview only; not stored in this repository."}}]
---
# Programming the R36S — dov

Board-oriented C/C++ examples cover SDL2 video/input, ALSA output, SSH/SCP and native-menu integration. Commands and credentials must be checked against the target image; examples may contend with EmulationStation for display ownership.
