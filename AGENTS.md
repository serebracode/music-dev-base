# AGENTS.md

This repository is a knowledge base for the owner and AI agents.

## Source of truth

- `sources/**/*.md` cards contain facts about external sources. Every card must use the schema in `maintenance/source.schema.json`.
- `docs/` contains synthesis, conclusions, workflows and research derived from cited cards.
- `catalog.json`, `maintenance/sources.json`, `sources/CATALOG*.md` and generated README blocks are outputs. Do not edit them by hand.
- One external source has one canonical card. Facet cards must set `canonical` to that card's id.

## Required workflow

1. Read the nearest `AGENTS.md`.
2. Edit or add source cards and analytical documents.
3. Run `python maintenance/build.py`.
4. Run `python maintenance/validate.py`.
5. Review the diff, especially licence/reuse, device scope and generated changes.

CI repeats these checks on every push and pull request.

## Evidence and safety

- Do not claim a page was checked unless it was opened.
- Do not invent licences, compatibility, MIDI/SysEx details, firmware addresses or checksums.
- Record exact device, firmware, transport, source version and evidence level.
- Source availability is not permission to copy. Check code, dependencies, fonts, samples and assets separately.
- Do not archive proprietary manuals, firmware, binaries or samples without explicit redistribution rights.
- Do not run downloaded code, flash hardware or write to a device unless the user explicitly requests it.
- Community reports remain separate `community-report` evidence and never override primary sources.

## Git

The owner may authorise direct changes to `main`. Schema migrations, mass rewrites and generator changes use a branch and reviewed PR. Never force-push or weaken protection rules.
