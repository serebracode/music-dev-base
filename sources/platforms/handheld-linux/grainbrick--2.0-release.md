# GrainBrick Beta 2.0 release

- **URL:** https://github.com/ETRNLIAM/GrainBrick/releases/tag/v2.0.0-beta.2
- **Автор / организация:** ETRNLIAM
- **Тип:** GitHub prerelease
- **Раздел и теги:** handheld Linux, KNULLI, granular synthesis, rhythm, MIDI
- **Задача:** закрепить точную версию GrainBrick 2.0 и отличия от Beta 1.0.1.
- **Краткое содержание:** major beta update с LIVE MODE, slice-based RHYTHM engine, расширенным ORBIX resonator, двумя wavetable oscillators, дополнительными grain controls, global tempo, MIDI Learn/Clock/transport и experimental BLE MIDI.
- **Статус знаний:** по release notes
- **Доступность:** публичный источник
- **Дата проверки:** 2026-11-18
- **Способ и результат проверки:** GitHub release metadata и release notes прочитаны через API; ZIP не скачивался, binary не запускался.
- **Версия / tag / commit:** v2.0.0-beta.2; опубликован 2026-11-17 19:36 UTC; prerelease.
- **Лицензия / условия:** собственный код GrainBrick закрыт; release notes указывают third-party license notices и source materials, где они требуются. Перед любым переиспользованием проверять содержимое конкретного ZIP.
- **Язык / платформы / зависимости:** Linux handheld consoles; KNULLI; availability/latency live input и BLE MIDI зависят от hardware, OS и peripherals.
- **Устройство / прошивка / транспорт:** tested devices в README этой версии — Original TrimUI Brick и Anbernic RG40XXV на KNULLI.
- **Связанные записи:** [подвижный README](grainbrick--readme.md), [приложения и переносимость](../../../docs/platforms/handheld-linux/apps-and-porting.md), [кросс-платформенная матрица](../../../docs/software-examples/README.md)

## Ограничения и следующий шаг

Это beta и не доказательство работы на RG353V, другом Anbernic, другой прошивке или с конкретным USB/BLE устройством. Следующий шаг для новой цели — установка только из release asset с backup, затем документированный test matrix. Репозиторий уже включён в квартальный мониторинг, который отслеживает latest release и tag.
