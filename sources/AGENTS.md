# Source-card rules

Every non-index Markdown file in this tree is a source card and starts with YAML frontmatter validated by `maintenance/source.schema.json`.

- Preserve the original URL and provenance.
- Put repository commits in `commit`; put file/blob hashes and other immutable evidence references in `verification_ref`.
- Use only enum values defined by the schema.
- Put repository reuse in `reuse`; keep asset/font/sample exceptions in `license_notes`.
- A duplicate URL requires `canonical` pointing to the canonical card id.
- Put all external update targets in `monitor`; `maintenance/sources.json` is generated.
- Put software catalogue entries in `software`; both README catalogues are generated.
- Keep interpretation and cross-source conclusions in `docs/`.

After editing, run `python maintenance/build.py && python maintenance/validate.py`.
