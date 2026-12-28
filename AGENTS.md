# AGENTS.md

This repository is a knowledge base for the owner and AI agents.

## Source of truth

- `sources/**/*.md` cards contain facts about external sources. Every card must use the schema in `maintenance/source.schema.json`.
- `docs/` contains synthesis, conclusions, workflows and research derived from cited cards.
- `catalog.json`, `maintenance/sources.json`, `sources/CATALOG*.md` and generated README blocks are outputs. Do not edit them by hand.
- One external source has one canonical card. Facet cards must set `canonical` to that card's id.
- Every new source card must include a teaser in its `software.preview` metadata: use a rights-cleared local preview when allowed, otherwise an external preview URL or `preview-pending.svg` placeholder with a clear reason. Never copy a project's image without checking redistribution rights.

## Required workflow

1. Read the nearest `AGENTS.md`.
2. Edit or add source cards and analytical documents.
3. Add or verify a teaser for every new catalog entry.
4. Run `python maintenance/build.py`.
5. Run `python maintenance/validate.py`.
6. Review the diff, especially teaser source/rights, licence/reuse, device scope and generated changes.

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

<!-- silver-rules:begin v1.2 -->
## Silver Rules

- Start from the correct checkout, branch and working-tree status. Read the project instructions, README and `PROJECT_MAP.md` (or its existing architecture overview). Use targeted search to read only the entry points, implementation and tests relevant to the task. Avoid rereading the entire repository or history.
- Keep a concise project map of architecture, data flow, key modules, entry points, test/build commands and relevant documentation. Use relative paths; update it only when these change. Reuse an existing overview rather than duplicating it.
- One writer per checkout. Protect other people's work and use an isolated worktree for independent changes. Keep changes small, respect existing architecture and design, and do not rewrite unrelated code.
- Use the minimum sufficient model and context. Prefer deterministic local computation to repeated model calls; keep heavy workloads bounded, monitor resource usage, and stop if they interfere with ongoing work.
- Make hypotheses explicit, measure before optimizing, compare against a baseline and preserve reproducible test inputs. Treat mocks and static checks as such; never claim an unverified result.
- Run relevant tests through the actual entry point where possible. Check diffs and minimize dependencies. Inspect CI triggers and expected cost before pushing; avoid unnecessary builds and paid compute. Do not bypass required CI or protection.
- Do not expose secrets, credentials or private data. Use existing authorized access and the minimum necessary scope. Do not expand permissions, change network settings, publish, release or make destructive changes without authorization.
- Preserve human authorship and required third-party attribution. No agent self-attribution in source, documentation, commits or release notes. Do not change Git identity, rewrite history, force-push or bypass hooks.
- For handoffs include the exact branch/commit, goals, constraints, verified results, open issues and next step. Keep project-specific decisions in the project documentation. Report concise facts and blockers, not repeated context.

Project-specific requirements remain in effect. These rules do not replace them or grant additional permissions.
<!-- silver-rules:end -->
