---
latest_date: "2026-11-20"
latest_ru: "Введены YAML-метаданные карточек, машинный catalog.json, генерация каталога ПО и мониторинга, а также CI-проверки схемы, дублей, ссылок и generated-файлов."
latest_en: "Introduced YAML card metadata, machine-readable catalog.json, generated software/monitoring indexes, and CI checks for schema, duplicates, links and generated files."
---

# Changelog

## 2026-11-20

- Converted 165 existing source cards to a fixed YAML-frontmatter schema.
- Added four canonical official-source cards required by the generated software catalogue and monitoring registry.
- Added deterministic generation for the RU/EN software catalogue, source catalogue, `catalog.json` and `maintenance/sources.json`.
- Added push/PR validation for metadata, duplicate URLs, relative links and stale generated artifacts.
- Preserved the README state banner as generated output because it is part of the repository dashboard.
