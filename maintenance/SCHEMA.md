# Source-card metadata

YAML frontmatter is the machine-readable source of truth. The formal schema is [source.schema.json](source.schema.json).

Key distinctions:

- `source_status`: availability/lifecycle of the source.
- `evidence`: official, primary, secondary, community or internal provenance.
- `verification`: how far this knowledge base verified the claim.
- `commit`: repository commit only; do not put a file/blob hash here.
- `verification_ref`: optional immutable reference used during verification, such as a Git blob SHA.
- `license_status`: confidence and complexity of the licence finding.
- `reuse`: engineering reuse class A/B/C/D/?.
- `monitor`: external endpoints used to generate `sources.json`.
- `software`: entries used to generate the RU/EN software catalogue.

`license` uses SPDX expressions where they are known. Custom, proprietary and mixed cases use `LicenseRef-*` and retain the original finding in `license_notes`.
