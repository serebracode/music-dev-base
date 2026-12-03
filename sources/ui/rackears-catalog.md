---
id: "source-ui-rackears-catalog"
title: "Rackears — каталог устройств и пользовательского кода"
url: "https://www.rackears.io/"
source_type: "web-page"
source_status: "active"
evidence: "secondary"
verification: "documented"
checked: "2026-12-03"
version: null
commit: null
license: "NOASSERTION"
license_status: "unknown"
license_notes: "Условия повторного использования текста и изображений сайта не установлены; лицензии проектов проверять отдельно в первоисточниках."
reuse: "D"
devices: ["digitone-ii", "sp-404mkii", "mpc-sample", "mpc-one-g2"]
topics: ["discovery", "firmware", "ui", "synthesizers"]
monitor: [{"id":"http:rackears-custom-code","name":"Rackears: custom code catalogue","kind":"http","url":"https://www.rackears.io/patches","order":180}]
software: []
---
# Rackears

Каталог устройств, самостоятельных проектов, прошивок и пользовательского кода. [Custom Code](https://www.rackears.io/patches) позволяет искать примеры по устройствам и переходить к авторам, исходникам и инструкциям. Это вторичный источник: версию, совместимость и права проверять по самому проекту.

## Связь с базой

- SP-404MKII: [DOOM-OS](../devices/roland/klangfeld-labs--doom-os.md), [SP-ETC](../devices/roland/tracelistener--sp-etc.md), [MIDI Conductor](../devices/roland/danielmcc123--doom-os-midi-conductor.md), [Tallfree](../devices/roland/mudb0y--tallfree.md).
- MPC Sample: [Rhythmer OS](../devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md), [Melodee](../devices/akai/keremimo--melodee-sample.md), [SampQOL OS](../devices/akai/snarebes--sampqol-os.md), [MiniMod](../devices/akai/ioma8--mpc-minimod.md). MPC Sample — отдельное устройство; совместимость с MPC One G2 не следует предполагать.
- Digitone II: [Overtone](../devices/elektron/complex-ping--overtone.md); каталог также указывает DigiGlide — требуется проверка исходного проекта.
- Кандидаты на отдельное исследование: [MINI-JV и MaiaOS](https://www.rackears.io/patches?page=2), [FM-STEP](https://www.rackears.io/patches/fm-step), [AM Mod](https://www.rackears.io/patches/am-mod). Данные Rackears о версиях, лицензиях и поддержке оборудования ещё не сверены с первоисточниками.

Для исследований UI искать проекты с демонстрацией экрана, browser emulator и editor; записывать конкретный режим работы и отличие устройства от настольного интерфейса. Сайт проверяется квартально вместе с другими источниками.
