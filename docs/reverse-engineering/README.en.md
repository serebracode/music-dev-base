# Firmware Review

Tools and workflow for reproducible analysis of firmware images from musical devices and controllers. This section covers images you own or are allowed to inspect; it is not a guide to bypassing protections.

## Recommended pipeline

1. **Preserve the input** — obtain the image lawfully, record device, version, source and SHA-256, and work on a copy.
2. **Binwalk** — identify signatures, containers, filesystems, compression and entropy; save complete output and tool version.
3. **ImHex** — manually inspect offsets, fields, magic values and unknown formats; keep pattern files and hypotheses.
4. **Ghidra** — select architecture and base address, run disassembly/decompilation, map functions, call graphs and structures; preserve project notes and scripts.
5. **Cross-check** — compare with documentation, multiple image versions, boot logs and safe tests; do not treat decompilation as vendor source code.

## Tools

- [Binwalk](../../sources/reverse-engineering/refirmlabs--binwalk.md) — MIT, extraction/signatures/entropy.
- [Ghidra](../../sources/reverse-engineering/nationalsecurityagency--ghidra.md) — Apache-2.0, disassembly/decompilation/graphs/scripts.
- [ImHex](../../sources/reverse-engineering/werwolv--imhex.md) — GPL-2.0-only, hex/pattern/structure analysis.

## Result format

For each study record the original image and hash, device and revision, firmware version, tools and versions, commands, extracted tree, offsets/addresses, hypotheses, confirmed facts, open questions and licence constraints.

## Safety

Do not execute extracted binaries on the main system, flash a device without a separate permission and recovery plan, or publish proprietary firmware, manuals or dumps without redistribution rights. Keep a read-only copy and an operation log.

[Русская версия](README.md)
