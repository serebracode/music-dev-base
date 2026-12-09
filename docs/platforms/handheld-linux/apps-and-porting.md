# Приложения, UI и переносимость

| Проект | Подтверждено источником | Не переносить как факт |
| --- | --- | --- |
| ChooChooTracker | SDL capture, выбор input, WAV recording, alpha-проект; автор сообщил успешный built-in capture на RG353V / ArkOS-based 4.19.172 | качество, persistence и переносимость built-in mic RG353V на другие images |
| BrickWorld suite | BrickSampler 2.0.0, BrickLooper 1.5.0, BrickTape 1.1.0, BrickFX 1.0.0, BrickAmbientFX 1.0.0; GPL-3.0; Python/Pygame/NumPy UI + native C/ALSA engines; Original TrimUI Brick + KNULLI | RG353V/другие handheld; независимое подтверждение latency, USB clock drift и long-session stability; BrickCompanion пока только анонсирован |
| GrainBrick Beta 2.0 (v2.0.0-beta.2) | Linux handheld instrument; LIVE MODE, RHYTHM, ORBIX, wavetable oscillators, tempo и MIDI; tested: Original TrimUI Brick + KNULLI и Anbernic RG40XXV + KNULLI | RG353V и остальные handheld для exact Beta 2.0; hardware-dependent USB audio/BLE MIDI; собственный код приложения не open source |
| [Jammr](../../../sources/platforms/handheld-linux/benwager--jammr.md) | C99/SDL2, 640×480, PortMaster ARM64, 10-lane overdub looper, WAV export, MIT core | Brick/Brick Pro, R36S, RG353V и latency/CPU не проверены; отдельные условия шрифтов и зависимостей |
| ECHOFIELD | C/SDL2 granulator для R36S, diagnostics, MIT | работа и USB capture на RG353V |
| TrackWerk | 8-track workflow, KNULLI/Android targets, GPL-3.0-or-later | готовая Linux-сборка RG353V |
| Pocket Synth | C++/SDL2, tested R36S/macOS, MIT | совместимость RG353V |
| Handkit | MIT SDK; pinned Zig/Clang, SDL3, packaging; Brick Pro/NextUI tested by author | обычный Brick и большинство соседних devices без device test; это не specialized audio engine |
| EUCLIDTRACK | 4-track workstation, button-first UI, Brick Pro stick mapping, external project storage | лицензия в корне не найдена; не считать код свободным донором |
| PolyBrik | Tracker CE port tested on Brick Pro/NextUI; synth/sample/edit/export documented | audio input, USB Audio и MIDI не поддерживаются; обычный Brick не device-tested |
| M8Tape | design для 24ch S24_3LE/44.1 kHz capture и split pipeline | реальный arecord capture на Brick автором не подтверждён; LICENSE в корне не найден |
| OZMA | WIP button workflow: notes, velocity, probability, timing | recording и performance не подтверждены; repository/licence не установлены |
| 404tui / sp404h | одно Go core для terminal/web/R36S; ArkOS, 640×480 и evdev; partial upstream test | TrimUI Brick, RG353V и другие images не проверены; валидировать USB serial, ALSA, framebuffer, ABI и packaging |

Подробная кросс-платформенная карта: [примеры музыкального софта по платформам](../../software-examples/README.md).

## Портирование

1. Сначала native prototype на компьютере с тем же SDL/ALSA-facing abstraction.
2. Зафиксировать target OS image, compiler/sysroot, ABI, architecture и libraries.
3. Собрать ARM64 binary воспроизводимо; на устройстве проверить file, ldd, input, output, capture, files, xruns и CPU.
4. Доставлять по SSH/SCP только после доказанного способа сети; USB-gadget SSH на RG40XX V/Nerves не означает тот же путь на RG353V.
5. UI проектировать для physical navigation, focus, REC/PLAY/ARM и читаемости малого экрана. Desktop/web prototypes не доказывают handheld UX.
6. Audio playback, capture и MIDI обнаруживать независимо; USB Audio card name не доказывает наличие PCM.
7. Хранить projects/user data вне обновляемого package directory.

Полный стартовый checklist: [TrimUI Brick / Brick Pro](trimui-brick-development.md).

Связанные UI-принципы: [интерфейсы музыкального ПО](../../ui/README.md).
