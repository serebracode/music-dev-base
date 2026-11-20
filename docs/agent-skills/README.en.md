# AI agent skills

[RU](README.md) | [EN](README.en.md)

This catalogue covers both **software development** and **interface design**. A skill is executable guidance for an agent, not verified truth and not a substitute for API documentation. Before use, compare it with the current code, documentation, licence and target platform.

## Catalogue

| Skill | Area | Purpose | Status |
| --- | --- | --- | --- |
| [audio-ui](../../sources/agent-skills/audio-ui--skill.md) | software + UI | accessible audio controls, installation, events and styling | found, v1.3.0 |
| [web-audio](../../sources/agent-skills/web-audio--skill.md) | software / audio runtime | AudioContext, ramps, audio-clock scheduling, live data, meters and MIDI | found, v1.2.1 |
| [design](../../sources/agent-skills/design--skill.md) | UI | visual direction, hierarchy, state feedback and non-generic skins | found, v1.3.0 |
| [vcv-panel](../../sources/agent-skills/vcv-panel--skill.md) | UI + tooling | reproducible VCV/MetaModule panels from a spec | found at commit 1d6632d8812d |
| [doc-hygiene](../../sources/agent-skills/elekloader--doc-hygiene.md) | documentation / software project | single source of truth, link audit and Markdown growth control | found, project-specific |
| [digitone-2-modding-skill](../../sources/agent-skills/complex-ping--digitone-2-modding-skill.md) | firmware development | ColdFire/SHARC mods, emulators, tests and recovery | found; OS 1.11, mixed licence |
| [MPC Plugin Builder SDK skills](../../sources/agent-skills/inmusic--mpc-plugin-builder-sdk.md) | MPC plug-in development | new, DSP, UI, build, test, package, deploy, presets and troubleshoot | 9 skills found at commit a5949cf6fe2c |
| `core` | claimed by website | framework-free core | **not found** in the current skills tree |

The audio/ui website still describes four skills including `core`, while the current repository and README ship three user-facing skills. Treat `core` as unavailable until `skills/core/SKILL.md` exists.

## Project workflow skills

These are bound to a particular project structure:

- [doc-hygiene](../../sources/agent-skills/elekloader--doc-hygiene.md), the elekloader documentation architecture and audit;
- [dn2 firmware agent workflow](../../sources/agent-skills/dn2-firmware-explore--agent-workflow.md), PR/test discipline and a ban on agent-driven flashing;

- [add-registry-item](../../sources/agent-skills/audio-ui--workflow-skills.md);
- `change-primitive`;
- `film-component`.

## Safe use

Select the smallest relevant skill, open its pinned primary source, verify commands, package manager, API names, paths and licence, then compare it with documentation for the exact dependency version. Do not automatically install packages, run commands, access the network or expose secrets. Run project tests and validate UI on the target environment. Record the skill commit/version in the research note or PR.

Repository instructions, current versioned documentation, observed behaviour, safety policy and licence terms override a skill.

Skills change quickly. Quarterly monitoring checks repository heads and the selected `SKILL.md` files; an alert requires manual review and never authorises automatic execution.

[Skill sources](../../sources/agent-skills/README.md) · [Interfaces](../ui/README.md) · [Licensing map](../software-examples/licensing-and-donors.en.md)
