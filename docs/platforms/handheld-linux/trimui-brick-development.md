# TrimUI Brick / Brick Pro: рабочая база для музыкального приложения

Обновлено: 2026-11-18. Этот документ переводит исследование в решения для разработки. Он не объявляет совместимость там, где есть только README, issue или пользовательский отчёт.

Дополнение 2026-11-30: [аппаратный профиль и план диагностики Brick](trimui-brick-hardware-capabilities.md) — RGB, sysfs, UART, USB Gadget, датчики, ограничения и измерения.

## Что выбрать как исходную цель

- **Обычный TrimUI Brick:** наиболее подтверждённый набор музыкальных приложений и отчётов о записи. Хорошая первая цель, если интерфейс можно построить на кнопках.
- **TrimUI Brick Pro:** два стика и больший экран полезны для непрерывного управления, но устройство проверяется отдельно. Известны проблемы Wi-Fi/стабильности и различия USB-аудио между прошивками.
- **RG353V:** удобен для более глубокой Linux-разработки и уже имеет отчёт о встроенном capture через ChooChooTracker. Это отдельный target с RK817, другой ABI и другими OS images.

Ни одинаковый SoC, ни общий идентификатор платформы, ни запуск одного приложения не доказывают одинаковый audio/MIDI path.

## Базовая архитектура приложения

### Audio и MIDI обнаруживаются раздельно

Не считать ALSA card с именем USB-Audio аудиоинтерфейсом. USB MIDI также относится к USB Audio class и может создать control/MIDI nodes без PCM.

При старте и hotplug:

1. перечислить ALSA cards;
2. отдельно проверить PCM playback endpoints;
3. отдельно проверить PCM capture endpoints;
4. отдельно перечислить raw MIDI/ALSA sequencer endpoints;
5. сохранить стабильный card id, но повторно разрешать его в текущий index;
6. не менять рабочий playback route из-за MIDI-only или capture-only устройства;
7. при исчезновении устройства остановить stream безопасно и предложить повторный выбор.

[NextUI #891](../../../sources/platforms/handheld-linux/nextui--issue-891-midi-as-dac.md) показывает реальный отказ: MIDI-only Novation Launch Control XL 3 был принят за DAC, после чего default PCM перестал открываться.

### Не доверять только default и asoundrc

В исследованной сборке NextUI libasound не читает пользовательский .asoundrc/asound.conf. Приложение, открывающее default, остаётся на внутреннем codec. Обход из trimui-fixes выбирает карту по ALSA id и передаёт SDL прямой AUDIODEV. Это полезный reference, а не универсально проверенная библиотека.

В собственном приложении нужен явный device selector, сохранение выбора и диагностика фактически открытого pcmCxDyp/capture node.

### Real-time граница

Audio callback не выполняет UI, файловые операции, JSON, сеть, логирование на SD или поиск устройств. Между callback и остальной программой — preallocated buffers и lock-free/ограниченная очередь. Запись конфигурации откладывается; M8Tape отдельно показывает, что частые SD writes могут давать слышимые сбои.

Фиксировать:

- sample format/rate/channels;
- period и buffer sizes;
- xruns/dropouts;
- callback worst case;
- CPU governor/frequency;
- Wi-Fi/Bluetooth state;
- SD card и direct/RAM recording mode;
- время и причину device re-open.

## Известные системные риски

| Риск | Доказательство | Что делать |
| --- | --- | --- |
| MIDI-only device принимается за DAC | NextUI issue #891, точные ALSA/sysfs данные | проверять наличие PCM playback, MIDI и capture независимо |
| Brick Pro зависает/перезагружается при Wi-Fi | firmware_brickpro issue #4 и связанный issue #1; отчёты нескольких OS | live/record test проводить с Wi-Fi on/off; сохранять recovery log; не обещать стабильность до собственного soak test |
| idle speaker noise на Brick Pro/spruceOS | spruceOS issue #1616, mixer A/B | gate HpSpeaker Switch только после проверки exact OS/mixer; не переносить numid между образами |
| NextUI default route игнорирует USB DAC | trimui-fixes, один pinned commit | открывать выбранный PCM явно; проверять hotplug и card renumbering |
| USB DAC работает не везде одинаково | конфликтующие пользовательские отчёты: failure и TruePOD | матрица exact DAC × device × OS × app; output не доказывает input |
| меньше latency не означает musical latency | MinUI-Zero измеряет emulator playback path | отдельно измерять MIDI-to-sound, live monitoring и recording round-trip |

## Подтверждённые параметры Brick Pro audio path

В spruceOS issue #1616 для конкретных builds указаны SUNXI-CODEC, playback S16_LE/48 kHz/stereo, MIC1/MIC2/ADC controls и HpSpeaker Switch. Это подтверждает наличие mixer controls в том образе, но не физическую разводку двух микрофонов, качество capture и не стабильность на другой OS.

## Доноры и референсы

| Проект | Что можно изучить | Статус и лицензия |
| --- | --- | --- |
| Handkit | pinned Zig/Clang toolchain, SDL3, GPU backends, controls, packaging/deploy | MIT; Brick Pro/NextUI проверен автором; обычный Brick не проверен |
| TrimUI Brick Resources / brickio | direct audio, USB I/O, MIDI hotplug, performance logging, LEDs/sticks | LICENSE в корне не найден 2026-11-18; reuse только после выяснения прав; часть device demo не подтверждена |
| EUCLIDTRACK | button-first UI, focus/edit layers, macros, scenes, looper, project persistence | лицензия в корне не найдена; использовать как behavioral/UI reference, код не копировать без условий |
| PolyBrik | SDL/ALSA port layer, action legend, desktop/device builds, upstream patch isolation | смешанные условия: MIT-подобная часть + запрет wholesale commercial clone + proprietary synth binaries + third-party licences |
| M8Tape | multichannel capture design, arecord format, USB power/autosuspend, split pipeline | LICENSE в корне не найден; реальный Brick capture в README всё ещё не подтверждён |
| MinUI-Zero | измерительная методика playback latency, buffer/guard trade-offs, Wi-Fi interference | license не подтверждена карточкой; использовать измерения только в их emulator context |
| TortOS | Buildroot/минимальная system image и быстрый boot | Installer GPL-3.0-or-later; OS и installer проверять отдельно |
| GrainBrick | hardware reports и продуктовые решения | reference only: собственный код приложения закрыт |

## UI-паттерны, которые стоит перенять

EUCLIDTRACK доказывает, что сложный синтезатор не требует touch или стиков:

- один явно видимый focus;
- d-pad для навигации;
- удержание Edit + d-pad для coarse/fine adjustment;
- отдельные modifier layers;
- action legend на экране;
- быстрые assign modes для modulation/macros;
- project data вне каталога приложения, чтобы обновление не уничтожало работу.

OZMA полезен как WIP-референс сочетания clip launching и пошагового редактирования в духе Elektron. Это не доказательство готовой записи или производительности.

## Сборка и доставка

Предпочтительный первый маршрут:

1. desktop prototype с теми же abstractions для audio, MIDI, input и project storage;
2. Handkit или собственный reproducible toolchain с pinned compiler/sysroot;
3. отдельный build profile для каждого device/OS/ABI;
4. package, который не хранит пользовательские проекты внутри обновляемого каталога;
5. deploy по поддержанному OS пути;
6. device report с commit, OS build и hardware revision.

Handkit собирает ARM64 приложения на macOS/Linux, но glibc baseline и firmware support различаются. ArkOS требует отдельного пути и более старого glibc baseline.

## Минимальная программа испытаний

### До звука

- device/model/board revision;
- OS image, release, kernel;
- file/ldd и ABI;
- input map, экран, sleep/resume;
- writable storage и atomic project save.

### Playback

- internal speaker/headphones;
- выбранный USB DAC;
- 44.1/48 kHz, S16/S24/float только если hardware/API подтверждает;
- period/buffer sweep;
- 30 минут steady load;
- reconnect и card index change;
- Wi-Fi off/on.

### Capture

- built-in mic;
- USB capture interface;
- empty-file/waveform-without-data failure;
- channel map, DC/noise/clipping;
- 10 s, 10 min и storage-bound take;
- reboot persistence отдельно.

### MIDI

- controller connected before launch;
- after launch;
- disconnect/reconnect;
- MIDI-only device while internal audio plays;
- multiple ports;
- timestamp/jitter and stuck-note recovery.

### Stability

- cold boot and resume;
- Wi-Fi toggle loop;
- SD writes during playback;
- CPU governor transitions;
- one-hour soak;
- recovery after audio/MIDI device loss.

## Неподтверждённые вопросы

- сопоставимое качество встроенных микрофонов;
- MIDI-to-sound latency одинаковой тестовой программы;
- round-trip/live-monitor latency;
- автономность при одинаковой DSP-нагрузке;
- Brick Pro Wi-Fi workaround на разных units и OS;
- обычный Brick с Handkit на реальном устройстве;
- реальная 24-channel capture M8Tape на Brick;
- точные условия переиспользования brickio, EUCLIDTRACK, M8Tape и MinUI-Zero.

До измерения эти пункты остаются research queue, а не характеристиками устройств.
