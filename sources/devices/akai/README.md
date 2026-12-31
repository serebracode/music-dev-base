# akai: технические источники

[RU](README.md) | [EN](README.en.md)

[Официальные инструкции](../../../docs/devices/mpc-one-g2/README.md)

- [Open MPC — Skin Studio](open-mpc--mpc-vst-plugins.md) — UI, Q-Links, SVG и экранные скины.
- [jazzyrhythmer/mpc-sample-rhythmer-os](jazzyrhythmer--mpc-sample-rhythmer-os.md) — MPC Sample beta groovebox layer, 22 engines/entries, GEN/Break и engine-specific sound visualization; отдельное устройство, не MPC One G2.
- [inmusic-software/mpc-plugin-builder-sdk](inmusic-software--mpc-plugin-builder-sdk.md) — Plugin Builder SDK: C++/DSP, ARM32/ARM64 builds, host simulator, UI/Q-Links и packaging. Требует OS >=3.10.1 и External Plugin Support; MPC One G2 в списке целей не назван, нужна аппаратная проверка.
- [keremimo/melodee-sample](keremimo--melodee-sample.md) — AGPL-3.0 16-track groovebox для MPC Sample: plug-in host, sampling, song/looper, mixer, UI/docs и тестовый workflow.
- [snarebes/SampQOL-OS](snarebes--sampqol-os.md) — закрытый SD-card QOL mod для MPC Sample 1.3.0; только reference, файлы нельзя зеркалировать или распространять.
- [ioma8/mpc-minimod](ioma8--mpc-minimod.md) — MIT Rust mod/research: sample workflow, DSP, looper, project converter, device probes и format findings.
- [Fannon/mpc-one-g2-qfg-bitwig-controller](fannon--mpc-one-g2-qfg-bitwig-controller.md) — JavaScript-контроллер Bitwig, MIDI pads, Q-Link, deduping. Совместимость: MPC One G2 явно указан.
- [TheKikGen/MPC-LiveXplore](thekikgen--mpc-livexplore.md) — Wiki, Linux/firmware exploration, mpcimg и ссылки на библиотеки. Совместимость: Live/X/Force/One; перенос выводов на G2 не подтверждён.
- [liotier/AkaiMPC](liotier--akaimpc.md) — Парсинг/генерация .progression и примеры MIDI .xpm. Совместимость: MPC family; G2 не проверен.

Дата проверки: 2026-11-19. Новые карточки сверены по README/LICENSE/CHANGELOG и pinned commits; код и оборудование не тестировались. Сведения о MPC Sample не доказывают совместимость с MPC One G2.

- [kurtjcu/MPC-project-file-definitions](kurtjcu--mpc-project-file-definitions.md) — Формат .xpj для firmware 3.7+: структура, automation, programs и анализ 18 проектов. Автор явно предупреждает о неполноте и UNCONFIRMED полях.

- [TheKikGen/MPCLiveXplore-libs](thekikgen--mpclivexplore-libs.md) — MIDI routing, ALSA public/private ports, LD_PRELOAD и анализ обмена контроллера. G2 не подтверждён.

- [p3r7/mpc-tools](p3r7--mpc-tools.md) — CLI-инструменты и Kaitai-описание PGM MPC2000XL. Исторический формат, не формат MPC One G2.

- [Akai-Preservation-Society/open-akai-research](akai-preservation-society--open-akai-research.md) — Карты памяти, boot paths и форматы винтажных MPC/S-series. Справочный контекст; не документация G2.
