# Источники: portable Linux music platforms

[RU](README.md) | [EN](README.en.md)

Первичные источники для [платформы handheld Linux](../../../docs/platforms/handheld-linux/README.md). Одна карточка соответствует одному URL; одинаковый проект может иметь несколько карточек для кода, руководства, issue и лицензии.

## Hardware, kernel и ОС

- [Anbernic RG353V/RG353VS](anbernic--rg353v-rg353vs.md), [PCB report](reddit--rg353v-pcb-mic.md), [Nuxnik teardown](nuxnik--rg353v-disassembly.md), [iFixit speaker](ifixit--rg353v-speaker.md), [iFixit board](ifixit--rg353v-board.md), [Linux patch](linux-rockchip--rg353v-vs-patch.md)
- [Linux RG353V DTS](linux--rg353v-dts.md), [RG353x DTSI](linux--rg353x-dtsi.md), [RK817 codec](linux--rk817-codec.md), [ALSA PCM](linux--alsa-pcm.md)
- [dArkOS build](darkos--build-rg353v.md), [DTS](darkos-kernel--rg353v-dts.md), [codec](darkos-kernel--rk817-codec.md), [state](darkos--asound-state-rk3566.md), [install](darkos--finishing-touches-rk3566.md), [asoundrc](darkos--rg353v-asoundrc.md)
- [TurboRelic state](turborelic--asound-state.md), [routing](turborelic--asound-conf.md)
- [ROCKNIX](rocknix--rg353.md), [ArkOS](arkos--repo.md), [ArkOS wiki](arkos--wiki.md)
- [KNULLI devices](knulli--supported-devices.md), [TrimUI Brick](knulli--trimui-brick.md), [Android audio input](android--audio-input.md)

## Apps и device reports

- [ChooChooTracker manual](choochootracker--manual.md), [SDL capture](choochootracker--sdl-capture.md), [Brick Pro issue](choochootracker--brick-pro-issue.md), [license](choochootracker--license.md)
- [BrickWorld site](brickworld--site.md), [GitHub/source](brickworld--github.md)
- [GrainBrick README](grainbrick--readme.md), [Beta 2.0 release](grainbrick--2.0-release.md), [USB-audio issue](grainbrick--usb-audio-issue.md)
- [ECHOFIELD](echofield--readme.md), [license](echofield--license.md)
- [TrackWerk](trackwerk--readme.md), [Pocket Synth](pocket-synth--readme.md)
- [TrimUI Brick Resources](trimui--resources.md), [Nerves RG40XX V](nerves--rg40xxv.md)
- [Android report](reddit--rg353v-android-mic.md), [mic mention](reddit--rg353v-mic-mention.md), [ChooChooTracker hardware report](reddit--choochootracker-mic-test.md)

## UI

- [audio/ui](audio-ui--repo.md)
- [norns UI library](norns--ui.md)

Все устойчивые external sources добавлены в квартальный мониторинг. Для GrainBrick достаточно одной repository-записи: она отслеживает latest release/tag и ключевые файлы; immutable-карточка конкретного релиза не требует отдельного дублирующего monitor target. Мониторинг не доказывает работу приложения, аудиоввода или совместимость.