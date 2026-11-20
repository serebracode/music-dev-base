# Навыки AI-агентов

[RU](README.md) | [EN](README.en.md)

Этот каталог относится одновременно к **разработке ПО** и **проектированию интерфейсов**. Skill — это исполняемая инструкция для агента, а не доказанный факт и не замена документации API. Перед применением агент обязан сверить skill с текущим кодом, документацией, лицензией и целевой платформой.

## Каталог

| Навык | Направление | Назначение | Статус |
| --- | --- | --- | --- |
| [audio-ui](../../sources/agent-skills/audio-ui--skill.md) | ПО + UI | доступные audio controls, установка компонентов, events и styling | найден, v1.3.0 |
| [web-audio](../../sources/agent-skills/web-audio--skill.md) | ПО / audio runtime | AudioContext, ramps, audio-clock scheduling, live data, meters, MIDI | найден, v1.2.1 |
| [design](../../sources/agent-skills/design--skill.md) | UI | visual direction, hierarchy, state feedback, skins без generic AI look | найден, v1.3.0 |
| [vcv-panel](../../sources/agent-skills/vcv-panel--skill.md) | UI + tooling | reproducible VCV/MetaModule panels from spec | найден на commit 1d6632d8812d |
| [doc-hygiene](../../sources/agent-skills/elekloader--doc-hygiene.md) | документация / software project | single source of truth, link audit и контроль разрастания Markdown | найден, project-specific |
| [digitone-2-modding-skill](../../sources/agent-skills/complex-ping--digitone-2-modding-skill.md) | firmware development | ColdFire/SHARC mods, emulators, tests и recovery | найден; OS 1.11, mixed licence |
| [MPC Plugin Builder SDK skills](../../sources/agent-skills/inmusic--mpc-plugin-builder-sdk.md) | MPC plug-in development | new, DSP, UI, build, test, package, deploy, presets и troubleshoot | найдено 9 skills на commit a5949cf6fe2c |
| `core` | заявлен сайтом | framework-free core | **не найден** в актуальном каталоге skills |

Сайт audio/ui ещё описывает четыре skills и `core`, но актуальный репозиторий и README содержат три пользовательских skills. До появления файла `skills/core/SKILL.md` считать его недоступным.

## Проектные workflow skills

Они привязаны к структуре конкретного проекта и не должны автоматически переноситься в другой проект:

- [doc-hygiene](../../sources/agent-skills/elekloader--doc-hygiene.md) — документационная архитектура и audit elekloader;
- [dn2 firmware agent workflow](../../sources/agent-skills/dn2-firmware-explore--agent-workflow.md) — PR/test discipline и запрет agent-driven flashing;

- [add-registry-item](../../sources/agent-skills/audio-ui--workflow-skills.md) — registry, manifests и docs;
- `change-primitive` — primitive, adapters, audio logic и generated docs;
- `film-component` — видео компонентов через внутреннее Remotion-приложение.

## Как применять

1. Определить задачу и выбрать минимальный skill.
2. Открыть карточку и первичный `SKILL.md` на закреплённом commit.
3. Проверить команды, package manager, имена API, paths и licence.
4. Сравнить инструкции с документацией текущей версии зависимости.
5. Не выполнять установку, shell-команды, сетевые действия и передачу секретов без явной необходимости.
6. Выполнить тесты проекта и проверить UI на целевой среде.
7. Записать использованный commit/version в исследование или PR.

При конфликте приоритет имеют требования нашего репозитория, документация целевой версии и проверяемое поведение. Skill не может отменить `AGENTS.md`, политику безопасности или лицензионные ограничения.

## Устаревание

Skills меняются быстрее стабильных спецификаций. Мониторинг ежеквартально проверяет repository head и сами `SKILL.md`. Сигнал обновления требует ручного diff: новые команды нельзя исполнять автоматически.

[Источники skills](../../sources/agent-skills/README.md) · [Интерфейсы](../ui/README.md) · [Лицензионная карта](../software-examples/licensing-and-donors.md)
