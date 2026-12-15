---
id: "source-reverse-engineering-nationalsecurityagency-ghidra"
title: "NationalSecurityAgency/ghidra"
url: "https://ghidra-sre.org/"
source_type: "repository"
source_status: "active"
evidence: "primary"
verification: "documented"
checked: "2026-12-15"
version: "current upstream documentation and repository"
commit: null
verification_ref: "official site, upstream README and Apache LICENSE reviewed"
license: "Apache-2.0"
license_status: "verified"
license_notes: "Ghidra is Apache-2.0; extensions, bundled components and analyzed third-party binaries keep their own terms."
reuse: "A"
devices: []
topics: ["firmware","reverse-engineering","disassembly","decompilation","scripting","java","python"]
monitor: [{"id":"github:NationalSecurityAgency/ghidra","name":"GitHub: NationalSecurityAgency/ghidra","kind":"github","repo":"NationalSecurityAgency/ghidra","files":["README.md","LICENSE","Ghidra/Features"],"order":520},{"id":"http:ghidra-sre","name":"Ghidra official site","kind":"http","url":"https://ghidra-sre.org/","order":1}]
software: [{"order":320,"group":"firmware-analysis","order":2,"name":"Ghidra","role_ru":"дизассемблер, декомпилятор, графы, скрипты и анализ архитектур прошивки","role_en":"disassembler, decompiler, graphing, scripting and firmware architecture analysis","summary_ru":"Apache-2.0 SRE-фреймворк NSA для интерактивного и автоматизированного анализа Windows/macOS/Linux-бинарников и разных instruction sets. Полезен после Binwalk для функций, графов вызовов, структур и скриптов Java/Python.","summary_en":"Apache-2.0 NSA SRE framework for interactive and automated analysis of binaries across platforms and instruction sets. After Binwalk it provides functions, call graphs, structures and Java/Python scripting.","platform_ru":"Windows/macOS/Linux; JDK 25; Java/Python extensions","platform_en":"Windows/macOS/Linux; JDK 25; Java/Python extensions","reuse":"A","preview":{"status":"verified-external","source_url":"https://github.com/NationalSecurityAgency/ghidra#readme","image_url":"https://raw.githubusercontent.com/NationalSecurityAgency/ghidra/master/Ghidra/Features/Base/src/main/resources/images/GHIDRA_3.png","alt_ru":"Интерфейс Ghidra Software Reverse Engineering Framework","alt_en":"Ghidra Software Reverse Engineering Framework interface","rights":"External source preview only; not stored in this repository.","order":521}}]
---

# NationalSecurityAgency/ghidra

Ghidra — фреймворк software reverse engineering с дизассемблером, декомпилятором, графами, анализом разных instruction sets и скриптами Java/Python. Работает интерактивно и в автоматизированном режиме.

## Для базы

Использовать после определения образа Binwalk: загрузить только рабочую копию, зафиксировать hash, выбрать правильную архитектуру и проверить базовые адреса/entry points. Ghidra помогает строить карту функций, call graph, структуры и экспортировать воспроизводимые результаты.

## Ограничения

Версия JDK, security advisories, плагины и исследуемая прошивка проверяются отдельно. Не считать декомпиляцию исходным кодом производителя.
