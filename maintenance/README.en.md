# Documentation monitoring

[RU](README.md) | [EN](README.en.md)

The [workflow](../.github/workflows/documentation-updates.yml) runs every three months: February, May, August and November 17 at 06:00 UTC (09:00 Minsk). Manual runs are available in Actions. Once merged, the next scheduled run is 2027-02-17. GitHub may delay scheduled jobs.

It checks the official device documentation pages and selected GitHub READMEs listed in [sources.json](sources.json). HTML visible text and document links are normalized; other responses are hashed. Downloaded code is never executed.

One bot-owned issue stores durable baseline hashes in a hidden JSON block. The first successful fetch establishes a baseline. Changes or fetch failures update/reopen that issue; failures also fail the Action. Good hashes survive failed fetches. Healthy unchanged checks do not edit the issue. The first run creates a baseline issue.

This detects possible changes, not verified new manual versions. Dynamic content can cause false positives; JavaScript pages may hide updates. Elektron may return 403; historical PDF links may return 404 and require repair. The download limit is 64 MiB, with a 45-second timeout per URL. Review findings and update cards through a PR. No automatic source edits or merges occur. GitHub notification settings determine delivery.

Scheduled execution starts only after the workflow is merged into main. Actions and Issues must be enabled. The workflow uses GITHUB_TOKEN with contents:read and issues:write. Branch protection settings are unchanged.
