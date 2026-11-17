# Приложения, UI и переносимость

| Проект | Подтверждено источником | Не переносить как факт |
| --- | --- | --- |
| ChooChooTracker | SDL capture, выбор input, WAV recording, alpha-проект; автор сообщил успешный built-in capture на RG353V / ArkOS-based 4.19.172 | качество, persistence и переносимость built-in mic RG353V на другие images |
| GrainBrick | Original TrimUI Brick + KNULLI, internal mic Brick, granular workflow | поддержка RG353V/RG40XX V; исходники закрыты |
| ECHOFIELD | C/SDL2 granulator для R36S, diagnostics, MIT | работа и USB capture на RG353V |
| TrackWerk | 8-track workflow, KNULLI/Android targets, GPL-3.0-or-later | готовая Linux-сборка RG353V |
| Pocket Synth | C++/SDL2, tested R36S/macOS, MIT | совместимость RG353V |

## Портирование

1. Сначала native prototype на компьютере с тем же SDL/ALSA-facing abstraction.
2. Зафиксировать target OS image, compiler/sysroot, ABI, architecture и libraries.
3. Собрать ARM64 binary воспроизводимо; на устройстве проверить `file`, `ldd`, input, output, capture, files, xruns и CPU.
4. Доставлять по SSH/SCP только после доказанного способа сети; USB-gadget SSH на RG40XX V/Nerves не означает тот же путь на RG353V.
5. UI проектировать для physical navigation, focus, REC/PLAY/ARM и читаемости 640×480. Desktop/web prototypes не доказывают handheld UX.

Связанные UI-принципы: [интерфейсы музыкального ПО](../../ui/README.md).
