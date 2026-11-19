# jazzyrhythmer/mpc-sample-rhythmer-os

- **URL:** https://github.com/jazzyrhythmer/mpc-sample-rhythmer-os
- **Автор / организация:** jazzy rhythmer и указанные upstream authors
- **Тип:** репозиторий, custom firmware/application layer, исследовательская документация
- **Раздел и теги:** MPC Sample, sampler, groovebox, synthesis, generative sequencing, sound visualization, embedded UI
- **Задача:** Изучить архитектуру открытого groovebox-слоя для MPC Sample и подход к engine-specific визуализации звучания.
- **Краткое содержание:** Rhythmer OS 0.2.0 превращает MPC Sample в 16-track groovebox на базе Melodee 0.3.0/sample-base. Репозиторий заявляет 22 instrument entries, 36 полных Rhythmer Kits, 2 888 sound selections, sampling, plugin hosting, GEN8, Acid и Break workflows. Особенно полезна документация, которая отделяет аналитическую визуализацию сигнала от символической геометрии, управляемой музыкальным состоянием.
- **Статус знаний:** по документации
- **Доступность:** доступен; release 0.2.0 помечен GitHub как prerelease
- **Дата проверки:** 2026-11-19
- **Способ и результат проверки:** Прочитаны README, release v0.2.0, LICENSE, THIRD_PARTY_NOTICES, SOURCE_LICENSES, ARCHITECTURE, DESIGN, UI_UX_SPEC, FINAL_UI_AUDIT, SOURCE_SOUND_CHARACTER_KO и VERIFICATION на закреплённом commit. Код, release archives и устройство не запускались.
- **Версия / tag / commit:** v0.2.0; main commit c42da620d6789f605080adffb6a8096634d09bc0
- **Лицензия / условия:** корневой код AGPL-3.0; состав mixed/copyleft: AGPL-3.0-only, GPL-3.0-only, MIT, OFL и другие component-specific terms. Официальный MPC Sample wordmark имеет отдельные trademark/asset conditions. Перед reuse нужен per-component audit.
- **Язык / платформы / зависимости:** C/C++, JUCE 9.0.5, sample-base/Melodee, ARM64/armv7 bridge и plugin sources; документация английская и частично корейская.
- **Устройство / прошивка / транспорт:** MPC Sample; SD/update packages по upstream. Physical-device controls, display, audio, installation и recovery автор оставляет owner beta validation.
- **Связанные записи:** [профиль MPC Sample](../../../docs/devices/mpc-sample/README.md), [визуализация звучания](../../../docs/research/sound-visualization.md), [MPC One G2](../../../docs/devices/mpc-one-g2/README.md)

## Полезные детали

### Архитектура

- Melodee/sample-base сохраняет sampling, sequencing, mixer, effects, project format, device I/O и recovery foundation.
- Project model владеет 16 tracks/patterns; GEN8 и Break создают native patterns вне audio callback.
- VST2/VST3 hosting и armv7 bridge происходят из upstream.
- Validation фиксирует runtime/source hashes, UI states, navigation contexts, plug-in controls, audio matrices и source provenance.

### Визуализация звучания

DESIGN.md описывает двадцать оригинальных engine-specific геометрических скульптур. Их движение питают track meter, held notes, pitch, pan, preset identity и selected kit pad. Upstream прямо указывает, что это **не spectrum, waveform и не per-pad meters**.

Renderer работает на screen thread: cadence 20 Hz, максимум 384 depth-sorted faces и 16 bounded gesture records; audio-thread work, allocations и taps не добавляются. Визуальными референсами названы OP-XY performance graphics и Robert Henke Lumiere, но artwork этих проектов не включён.

Это ценный reference для семантического UI: изображение выражает identity/behavior engine и performance state, а не притворяется измерительным прибором.

### Измерение звука

SOURCE_SOUND_CHARACTER_KO отдельно описывает измерение 2 659 selections при фиксированных note/velocity/gate условиях, диагностику peak, RMS, DC и clipping и повторные long-hold tests. Это хороший пример разделения sound QA и художественной визуализации.

## Ограничения и следующий шаг

Не смешивать MPC Sample с MPC One G2 и не считать software preview аппаратной проверкой. Перед установкой нужны точная модель, recovery path, backup и owner-run test plan. Для повторного использования сначала выбрать конкретный компонент, проверить его SPDX/NOTICE/source pin и совместимость AGPL/GPL всей поставки.
