# External source monitoring

[RU](README.md) | [EN](README.en.md)

The [Quarterly external source updates](../.github/workflows/documentation-updates.yml) workflow runs on February, May, August, and November 17 at 06:00 UTC (09:00 Minsk), and can also be started manually through Actions → Run workflow. The next scheduled run is 2027-02-17. GitHub may delay scheduled jobs.

## What is checked

The quarterly cycle covers **both software and documentation**: application repositories and releases, LICENSE/README/CHANGELOG files, official manuals, support/firmware/download pages and related project sites.

[sources.json](sources.json) contains every external source currently used by the knowledge base:

- official support pages, manuals, firmware/download pages, and PDFs for Digitone II, MPC One G2, and SP-404MKII;
- GitHub projects from all current Elektron, Akai, and Roland source cards;
- experimental SP-404MKII firmware projects: DOOM OS, SP-ETC, MIDI Conductor, and Side-Piece;
- handheld Linux: OS/SDK projects, music applications, source repositories, README/LICENSE files, technical issues, and dated developer reports for Brick, Brick Pro, and RG353V.

For HTTP sources, visible text and relevant documentation links are normalized and compared; PDFs and other responses are hashed. For each GitHub repository, the workflow checks its default-branch commit, latest release, latest tag, and the blob SHAs of README.md, CHANGELOG.md, and LICENSE when present. It never runs code, installs firmware, or downloads release assets.

## Deliberately out of scope

Changes **inside** music-dev-base do not need an external detector: Git history, commits, and GitHub notifications already provide that record. The private Digitool repository is also excluded: this repository's default Action token should not gain access to a different private project.

## State and response

One bot-owned GitHub Issue named [docs-monitor] External source updates holds a hidden JSON baseline. The first run after this schema change creates a new baseline for all sources. When a source changes, disappears, or cannot be fetched, the issue is updated or reopened; failures also fail the Action. A fetch failure never replaces the last good state.

A detected change is a review signal, not proof of a new compatible version. Check release, licence, device model, and firmware manually, then update the relevant card. The monitor never commits changes or merges automatically.

## Maintaining the list

`sources.json` is generated from each card's `monitor` field and must not be edited manually. After changing a card, run `python maintenance/build.py`, then `python maintenance/validate.py`. For GitHub sources, list the relevant README/LICENSE/CHANGELOG/SKILL.md files in `monitor`. Do not add large PDFs, firmware, binaries, or private sources without a separate access and retention policy.

## Preview candidates

Run `python maintenance/collect_previews.py` to inspect every public GitHub source card for image links in its README. The generated `preview-candidates.json` is an audit queue: it records external origins only and does not download, copy or approve images. Promote a teaser only after checking it: a platform or OS gets its logo, a device or firmware gets a device photo or screen capture, an interface or application gets a real screenshot; badges, avatars and GitHub-generated cards are not used. The teaser must clearly belong to the subject of the card, load without authorisation and be permitted for display; record its natural size in `width`/`height` so that the card does not stretch a picture with a different aspect ratio; then add it to that source card's `software[].preview` metadata.

[Metadata schema](SCHEMA.md) · [Migration report](MIGRATION_REPORT.md)
