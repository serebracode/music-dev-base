# Мониторинг внешних источников

[RU](README.md) | [EN](README.en.md)

GitHub Action [Quarterly external source updates](../.github/workflows/documentation-updates.yml) запускается 17 февраля, мая, августа и ноября в 06:00 UTC (09:00 Минск), а также вручную через Actions → Run workflow. Следующий плановый запуск — 2027-02-17. GitHub может запускать scheduled jobs с задержкой.

## Что проверяется

Квартальный цикл охватывает **и софт, и документацию**: репозитории и releases приложений, LICENSE/README/CHANGELOG, официальные manuals, support/firmware/download pages и связанные сайты проектов.

[Список источников](sources.json) содержит все внешние источники, на которые сейчас опирается база знаний:

- официальные страницы поддержки, manuals, firmware/download pages и PDF для Digitone II, MPC One G2 и SP-404MKII;
- проекты GitHub из всех текущих карточек Elektron, Akai и Roland;
- экспериментальные SP-404MKII firmware-проекты: DOOM OS, SP-ETC, MIDI Conductor и Side-Piece;
- handheld Linux: OS/SDK, музыкальные приложения, source repositories, README/LICENSE, технические issues и датированные developer reports по Brick, Brick Pro и RG353V;
- UI и spatial audio: VCV Rack, SP4T, SAF, panel generators и связанные licence pages;
- agent skills для разработки ПО и интерфейсов: repository head, AGENTS.md и выбранные SKILL.md.

Для HTTP-источников сравниваются нормализованный видимый текст и релевантные ссылки документации; PDF и остальные ответы хешируются. Для каждого GitHub-репозитория проверяются default-branch commit, latest release, latest tag и blob SHA файлов README.md, CHANGELOG.md, LICENSE — если они существуют. Скрипт не запускает код, не устанавливает firmware и не скачивает release assets.

## Что намеренно не проверяется

Изменения **внутри** music-dev-base не нуждаются во внешнем детекторе: они уже отражены в Git history, commits и GitHub notifications. Приватный Digitool тоже не включён: стандартный токен Action этого репозитория не должен получать доступ к другому приватному проекту.

## Состояние и реакция

Одна bot-owned GitHub Issue с заголовком [docs-monitor] External source updates хранит скрытый JSON baseline. При первом запуске после обновления схемы все источники создадут новую базовую отметку. При изменении, отсутствии источника или ошибке запросов issue обновляется/переоткрывается; ошибки также делают Action неуспешным. Удачное прежнее состояние не заменяется ошибкой.

Изменение — это сигнал к проверке, а не доказательство новой совместимой версии. Надо вручную сверить релиз/лицензию/модель/firmware и затем обновить карточки. Сам монитор ничего не коммитит и не выполняет автоматический merge.

## Поддержка списка

`sources.json` генерируется из поля `monitor` карточек и вручную не редактируется. После изменения карточки запусти `python maintenance/build.py`, затем `python maintenance/validate.py`. Для GitHub в `monitor` перечисляются ключевые README/LICENSE/CHANGELOG/SKILL.md. Большие PDF, прошивки, binaries и приватные источники не добавляются без отдельной политики доступа и хранения.

## Кандидаты для preview

Команда `python maintenance/collect_previews.py` проходит по всем публичным GitHub-карточкам и извлекает из их README ссылки на изображения. Полученный `preview-candidates.json` — очередь проверки: он сохраняет только внешнее происхождение, не скачивает и не одобряет изображения. В `software[].preview` переносится тизер после проверки: платформа или ОС — логотип, устройство или прошивка — фото устройства или снимок экрана, интерфейс или приложение — реальный скриншот; бейджи, аватары и сгенерированные GitHub карточки не используются. Тизер должен однозначно относиться к предмету карточки, открываться без авторизации и быть допустимым для отображения; в `width`/`height` записываются натуральные размеры, чтобы карточка не растягивала изображение с другим соотношением сторон.

[Схема метаданных](SCHEMA.md) · [Отчёт миграции](MIGRATION_REPORT.md)
