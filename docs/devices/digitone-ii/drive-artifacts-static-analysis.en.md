# Static analysis of public Drive artifacts for Digitone II

Reviewed 2026-11-21. This is a reproducible record of read-only analysis, not firmware-installation guidance. The binary archives and SYX files are not copied into this knowledge base.

## Cards and boundaries

| Artifact | Card | Status |
| --- | --- | --- |
| Tracker 16 0.16.0-beta.9 | [source](../../../sources/devices/elektron/drive--tracker-16-beta.md) | closed Bitwig beta; inspected statically, not run |
| DN2 LXR-02 Engines v1.0 | [source](../../../sources/devices/elektron/drive--digitone-ii-lxr02-engines.md) | custom firmware; container inspected, not tested on DN2 |
| DN2 Song Mode Augmented | [source](../../../sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md) | experimental firmware; container inspected, not tested on DN2 |

## What the SYX inspection established

Both DN2 files use Elektron SysEx transport and an `ELE3` container, product code `52` (Digitone II), with declared build `0050/1.10E`. Local `dnfw inspect` parsed the transport and all sections; packet checksums, content checksum, section stream sums, and the HMAC-SHA256 trailer reproduce. Each image fits the toolchain's 2 MiB update buffer.

A comparison of **LXR against Song**, not against a stock image, finds identical metadata, bootstrap, and updater sections. MAIN OS differs by 4,527 bytes in 25 regions, and the LXR blob is 202,892 bytes larger; 19 unshifted bytes differ within their shared blob span. That is consistent with functional changes being located in MAIN OS/blob, but it does not identify the meaning of individual bytes, machines, or assets.

Song passes the parser's configured limits. For LXR, `dnfw` reports that MAIN OS/blob exceed its configured compression-window limits. This is a structural warning from the tool, not proof of either failed booting or safety.

## Documented features are not device evidence

- The LXR README claims Drum, Snare, Cymbal/Clap, and HiHat machines, four parameter pages, and DSP/sample limitations.
- The Song README claims transpose, offset, direction, tempo, and auto-scroll additions to Song Mode, while explicitly stating physical validation has not been performed.
- Tracker 16's README/guide describes a Bitwig Note Grid tracker without an internal audio generator; its archive includes an installer and unsigned launchers, so it was not run.

## Practical consequence

These artifacts are useful research evidence: they establish format, declared baseline, published feature claims, and targets for a future diff against the exact stock 1.10E. They do not grant permission to redistribute, flash, rebuild, or port code. Any device experiment starts with a backup, recovery path, exact firmware match, and separate validation plan.
