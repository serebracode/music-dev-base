# Приложения, UI и переносимость

| Проект | Подтверждено источником | Не переносить как факт |
| --- | --- | --- |
| ChooChooTracker | SDL capture, выбор input, WAV recording, alpha-проект; автор сообщил успешный built-in capture на RG353V / ArkOS-based 4.19.172 | качество, persistence и переносимость built-in mic RG353V на другие images |
| BrickWorld suite | BrickSampler 2.0.0, BrickLooper 1.5.0, BrickTape 1.1.0, BrickFX 1.0.0, BrickAmbientFX 1.0.0; GPL-3.0; Python/Pygame/NumPy UI + native C/ALSA engines; Original TrimUI Brick + KNULLI | RG353V/другие handheld; независимое подтверждение latency, USB clock drift и long-session stability; BrickCompanion пока только анонсирован |
| GrainBrick Beta 2.0 (v2.0.0-beta.2) | Linux handheld instrument; LIVE MODE, RHYTHM, ORBIX, wavetable oscillators, tempo и MIDI; tested: Original TrimUI Brick + KNULLI и Anbernic RG40XXV + KNULLI | RG353V и остальные handheld для exact Beta 2.0; hardware-dependent USB audio/BLE MIDI; собственный код приложения не open source |
| ECHOFIELD | C/SDL2 granulator для R36S, diagnostics, MIT | работа и USB capture на RG353V |
| TrackWerk | 8-track workflow, KNULLI/Android targets, GPL-3.0-or-later | готовая Linux-сборка RG353V |
| Pocket Synth | C++/SDL2, tested R36S/macOS, MIT | совместимость RG353V |

Подробная кросс-платформенная карта: [примеры музыкального софта по платформам](../../software-examples/README.md).

## Портирование

1. Сначала native prototype на компьютере с тем же SDL/ALSA-facing abstraction.
2. Зафиксировать target OS image, compiler/sysroot, ABI, architecture и libraries.
3. Собрать ARM64 binary воспроизводимо; на устройстве проверить file, ldd, input, output, capture, files, xruns и CPU.
4. Доставлять по SSH/SCP только после доказанного способа сети; USB-gadget SSH на RG40XX V/Nerves не означает тот же путь на RG353V.
5. UI проектировать для physical navigation, focus, REC/PLAY/ARM и читаемости 640×480. Desktop/web prototypes не доказывают handheld UX.

Связанные UI-принципы: [интерфейсы музыкального ПО](../../ui/README.md).