#!/usr/bin/env python3
"""Build deterministic indexes from source-card YAML frontmatter."""
from __future__ import annotations
import argparse
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "maintenance" / "source.schema.json"
CARD_EXCLUDES = {"README.md", "README.en.md", "CATALOG.md", "CATALOG.en.md", "AGENTS.md"}
STATUS_BEGIN = "<!-- BEGIN GENERATED STATUS -->"
STATUS_END = "<!-- END GENERATED STATUS -->"
SOFTWARE_BEGIN = "<!-- BEGIN GENERATED SOFTWARE CATALOG -->"
SOFTWARE_END = "<!-- END GENERATED SOFTWARE CATALOG -->"

GROUPS = [
    ("desktop-ui", "Desktop, mobile, web и embedded UI", "Desktop, mobile, web and embedded UI"),
    ("modular-spatial", "Modular, spatial audio и panel tooling", "Modular, spatial audio and panel tooling"),
    ("elektron", "Elektron Digitone II и Digi", "Elektron Digitone II and Digi"),
    ("roland", "Roland SP-404MKII", "Roland SP-404MKII"),
    ("akai", "Akai MPC", "Akai MPC"),
    ("handheld", "Handheld Linux, Android и appliance OS", "Handheld Linux, Android and appliance OS"),
    ("norns", "monome norns", "monome norns"),
]

TEASER_WIDTH, TEASER_HEIGHT = 160, 120
CARD_SPACER = '<img src="assets/spacer.svg" width="2000" height="1" alt="">'

def split_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
    try:
        raw, body = text[4:].split("\n---\n", 1)
    except ValueError as exc:
        raise ValueError(f"{path.relative_to(ROOT)}: unterminated YAML frontmatter") from exc
    data = yaml.safe_load(raw)
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(ROOT)}: frontmatter is not a mapping")
    return data, body.lstrip("\n")

def card_paths():
    return sorted(
        p for p in (ROOT / "sources").rglob("*.md")
        if p.name not in CARD_EXCLUDES and p.relative_to(ROOT).as_posix() not in {"sources/README.md", "sources/README.en.md"}
    )

def load_cards():
    cards = []
    for path in card_paths():
        data, _ = split_frontmatter(path)
        cards.append({"path": path.relative_to(ROOT).as_posix(), **data})
    return cards

def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"

def monitor_registry(cards):
    items = []
    for card in cards:
        for item in card.get("monitor", []):
            clean = {k: v for k, v in item.items() if k != "order"}
            items.append((item["order"], clean))
    items.sort(key=lambda row: row[0])
    ids = [item["id"] for _, item in items]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate monitoring id in card frontmatter")
    return {
        "schema_version": 2,
        "description": "Generated from source-card frontmatter. Do not edit directly.",
        "sources": [item for _, item in items],
    }

def software_entries(cards):
    result = []
    for card in cards:
        for entry in card.get("software", []):
            result.append({"path": card["path"], **entry})
    return sorted(result, key=lambda x: (x["order"], x["name"].casefold(), x["path"]))

def teaser_size(preview):
    """Fit images inside the thumbnail bounds without distorting their proportions."""
    width, height = preview.get("width") or 0, preview.get("height") or 0
    if width and height:
        scale = min(TEASER_WIDTH / width, TEASER_HEIGHT / height)
        return max(1, round(width * scale)), max(1, round(height * scale))
    return TEASER_WIDTH, None

def preview_cell(row, lang):
    preview = row.get("preview", {})
    source_url = preview.get("source_url")
    image_url = preview.get("image_url")
    alt = preview.get("alt_ru" if lang == "ru" else "alt_en") or row["name"]
    if preview.get("status") in {"verified-external", "licensed-local"} and image_url and source_url:
        width, height = teaser_size(preview)
        dimensions = f'width="{width}"' + (f' height="{height}"' if height else '')
        return (
            f'<a href="{html.escape(source_url, quote=True)}">'
            f'<img src="{html.escape(image_url, quote=True)}" {dimensions} alt="{html.escape(alt, quote=True)}">'
            "</a>"
        )
    pending = "Тизер пока не найден" if lang == "ru" else "Preview not available"
    target = source_url or row["path"]
    return f'<a href="{html.escape(target, quote=True)}"><img src="assets/previews/preview-pending.svg" width="160" height="120" alt="{pending}"></a>'

def software_block(cards, lang):
    entries = software_entries(cards)
    if lang == "ru":
        lines = [
            "Полный индекс программных проектов, ОС, прошивок, плагинных технологий, движков и скриптов формируется из метаданных карточек.",
            "",
            "Каждый проект — карточка одинаковой ширины: слева проверенный тизер (экран, логотип или фото) или ссылка на его первоисточник, справа — практическое назначение, платформа, reuse и карточка с фактами. В репозитории не хранятся чужие изображения без явного права на распространение.",
            "",
            "Цветной тег обозначает среду. Подпись рядом — предварительная категория использования; конкретные условия проверяй в карточке источника.",
        ]
    else:
        lines = [
            "This index of software projects, operating systems, firmware, plug-in technologies, engines and scripts is generated from source-card metadata.",
            "",
            "Each project is a full-width card: its left side is a verified teaser (screen, logo or photo) or a link to its visual source; its right side gives practical purpose, platform, reuse and the fact card. The repository does not store third-party images without explicit redistribution rights.",
            "",
            "The coloured tag identifies the platform family. The adjacent label is a preliminary reuse category; check the source card for exact terms.",
        ]
    for group, ru, en in GROUPS:
        rows = [x for x in entries if x["group"] == group]
        if not rows:
            continue
        lines += ["", f"### {ru if lang == 'ru' else en}", ""]
        for row in rows:
            role = row.get("summary_ru" if lang == "ru" else "summary_en") or (row["role_ru"] if lang == "ru" else row["role_en"])
            platform = row["platform_ru"] if lang == "ru" else row["platform_en"]
            name = html.escape(row["name"])
            href = html.escape(row["path"], quote=True)
            role = html.escape(role)
            platform = html.escape(platform)
            reuse_label = ({"A": "Разрешительная лицензия", "B": "Copyleft — открытый код", "C": "Смешанные или особые условия", "D": "Только для изучения", "?": "Условия не классифицированы"} if lang == "ru" else {"A": "Permissive licence", "B": "Copyleft — open source", "C": "Mixed or conditional terms", "D": "Reference only", "?": "Terms not classified"})[row["reuse"]]
            lines += [
                '<table width="100%"><tr>',
                f'<td width="176" align="center" valign="middle">{preview_cell(row, lang)}</td>',
                '<td valign="top">',
                f'<strong><a href="{href}">{name}</a></strong><br>',
                f"{role}<br>",
                f'<img src="https://img.shields.io/badge/{quote(group.replace("-", "--"), safe="")}-2563eb?style=flat" alt="{html.escape(ru if lang == "ru" else en, quote=True)}"> '
                f'<img src="https://img.shields.io/badge/{quote(reuse_label.replace("-", "--"), safe="")}-555555?style=flat" alt="{html.escape(reuse_label, quote=True)}"> '
                f'<img src="https://img.shields.io/badge/{quote((row["platform_ru"] if lang == "ru" else row["platform_en"]).replace("-", "--"), safe="")}-64748b?style=flat" alt="{platform}">',
                CARD_SPACER,
                '</td></tr></table>',
                "",
            ]
    return "\n".join(lines).rstrip()

def source_catalog(cards, lang):
    title = "# Машиночитаемый каталог источников" if lang == "ru" else "# Machine-readable source catalogue"
    note = "Файл сформирован из YAML frontmatter. Карточки community-report отделены от остальных свидетельств." if lang == "ru" else "Generated from YAML frontmatter. Community reports are separated from other evidence."
    lines = [title, "", "[RU](CATALOG.md) | [EN](CATALOG.en.md)", "", note]
    regular = [c for c in cards if c["source_type"] != "community-report"]
    community = [c for c in cards if c["source_type"] == "community-report"]
    groups = {}
    for card in regular:
        section = "/".join(Path(card["path"]).parts[1:-1]) or "root"
        groups.setdefault(section, []).append(card)
    for section in sorted(groups):
        lines += ["", f"## {section}", "", "| Карточка | Тип | Свидетельство | Проверено | Reuse |" if lang == "ru" else "| Card | Type | Evidence | Checked | Reuse |", "| --- | --- | --- | --- | --- |"]
        for card in sorted(groups[section], key=lambda c: c["title"].casefold()):
            rel = Path(card["path"]).relative_to("sources").as_posix()
            lines.append(f"| [{card['title']}]({quote(rel, safe='/#?=&:+@')}) | {card['source_type']} | {card['evidence']} | {card['checked']} | {card['reuse']} |")
    lines += ["", "## Свидетельства сообщества" if lang == "ru" else "## Community evidence", "", "| Карточка | Проверено | Устройства |" if lang == "ru" else "| Card | Checked | Devices |", "| --- | --- | --- |"]
    for card in sorted(community, key=lambda c: c["title"].casefold()):
        rel = Path(card["path"]).relative_to("sources").as_posix()
        lines.append(f"| [{card['title']}]({quote(rel, safe='/#?=&:+@')}) | {card['checked']} | {', '.join(card['devices']) or '—'} |")
    return "\n".join(lines) + "\n"

def replace_between(text, begin, end, body):
    if begin in text and end in text:
        pattern = re.escape(begin) + r".*?" + re.escape(end)
        return re.sub(pattern, begin + "\n" + body.rstrip() + "\n" + end, text, flags=re.S)
    raise ValueError(f"generated markers missing: {begin}")

def changelog_status(cards, lang):
    data, _ = split_frontmatter(ROOT / "CHANGELOG.md")
    count = len(monitor_registry(cards)["sources"])
    date = data["latest_date"]
    summary = data["latest_ru"] if lang == "ru" else data["latest_en"]
    if lang == "ru":
        months = ["", "января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"]
        y, m, d = map(int, date.split("-"))
        return f"> **Обновлено {d} {months[m]} {y}.** {summary} Квартально отслеживаются **{count} внешних источников**."
    from datetime import date as Date
    dt = Date.fromisoformat(date)
    return f"> **Updated {dt.strftime('%-d %B %Y')}.** {summary} Quarterly monitoring covers **{count} external sources**."

def generated_files():
    cards = load_cards()
    catalog = {"schema_version": 1, "generated_from": "sources/**/*.md frontmatter", "cards": sorted(cards, key=lambda c: c["id"])}
    outputs = {
        ROOT / "catalog.json": json_text(catalog),
        ROOT / "maintenance" / "sources.json": json_text(monitor_registry(cards)),
        ROOT / "sources" / "CATALOG.md": source_catalog(cards, "ru"),
        ROOT / "sources" / "CATALOG.en.md": source_catalog(cards, "en"),
    }
    for name, lang, heading, next_heading in [
        ("README.md", "ru", "## Каталог ПО", "## Открытые компоненты"),
        ("README.en.md", "en", "## Software catalogue", "## Open components"),
    ]:
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        text = replace_between(text, STATUS_BEGIN, STATUS_END, changelog_status(cards, lang))
        text = replace_between(text, SOFTWARE_BEGIN, SOFTWARE_END, software_block(cards, lang))
        outputs[path] = text
    return outputs

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if generated files differ")
    args = parser.parse_args()
    bad = []
    for path, content in generated_files().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                bad.append(path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if bad:
        print("Generated files are stale: " + ", ".join(bad), file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

