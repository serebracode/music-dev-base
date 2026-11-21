# Статический разбор публичных Drive-артефактов для Digitone II

Проверено: 2026-11-21. Это воспроизводимая запись о read-only анализе, а не инструкция по установке firmware. Бинарные архивы и SYX в базу не копируются.

## Карточки и границы

| Артефакт | Карточка | Статус |
| --- | --- | --- |
| Tracker 16 0.16.0-beta.9 | [source](../../../sources/devices/elektron/drive--tracker-16-beta.md) | закрытый Bitwig beta; статически просмотрен, не запускался |
| DN2 LXR-02 Engines v1.0 | [source](../../../sources/devices/elektron/drive--digitone-ii-lxr02-engines.md) | custom firmware; container разобран, на DN2 не тестировался |
| DN2 Song Mode Augmented | [source](../../../sources/devices/elektron/drive--digitone-ii-song-mode-augmented.md) | experimental firmware; container разобран, на DN2 не тестировался |

## Что показал разбор SYX

Оба DN2 файла являются Elektron SysEx transport с контейнером `ELE3`, product code `52` (Digitone II) и declared build `0050/1.10E`. Локальный `dnfw inspect` корректно прочитал transport и все sections; packet checksums, content checksum, section stream sums и HMAC-SHA256 trailer воспроизводятся. Каждый image укладывается в используемый toolchain 2 MiB update buffer.

Сравнение **LXR против Song**, а не против stock image, показывает одинаковые metadata, bootstrap и updater sections. Между ними различаются MAIN OS (4,527 bytes в 25 regions) и blob section: LXR blob на 202,892 bytes больше; в общей длине blob различаются 19 unshifted bytes. Это согласуется с тем, что содержательные изменения находятся в MAIN OS/blob, но не устанавливает назначение конкретных байтов, машин или assets.

Song image проходит заданные в parser limits. Для LXR `dnfw` сообщил выход MAIN OS/blob за его configured compression-window limits. Это структурное предупреждение инструмента, не доказательство того, что image не загрузится или безопасен.

## Документированные функции — не device evidence

- LXR README заявляет Drum, Snare, Cymbal/Clap и HiHat machines, четыре parameter pages и ограничения DSP/samples.
- Song README заявляет transpose, offset, direction, tempo и auto-scroll additions для Song Mode; тот же README явно говорит, что physical validation не сделана.
- Tracker 16 README/guide описывает Bitwig Note Grid tracker без встроенного audio generator; archive включает installer and unsigned launchers и поэтому не запускался.

## Практическое следствие

Эти артефакты полезны как исследовательские evidence: подтверждают формат, declared baseline, published feature claims и точки для дальнейшего diff с точной stock 1.10E. Они не являются разрешением на распространение, flashing, обратную сборку или перенос кода. Любой device experiment начинается с backup, recovery path, exact firmware match и отдельного плана теста.
