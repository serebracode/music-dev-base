# elektron: технические источники

[RU](README.md) | [EN](README.en.md)

[Официальные инструкции](../../../docs/devices/digitone-ii/README.md)

- [angellinares/dn2_firmware_explore](angellinares--dn2-firmware-explore.md) — ключевой DN2 OS 1.11 toolchain: ELE3, ColdFire/SHARC, guarded mods, compatibility matrix, Waverider, emulator и recovery evidence.
- [Digitone II Mods browser tools](angellinares--dn2-firmware-explore-site.md) — static Mod Composer, Firmware Check, LFO/glyph tools; processing локально.

- [elekloader/digiemu](elekloader--digiemu.md) — firmware emulator и headless checker для Digitakt/Digitone mk1 и Models; DN2 не заявлен как поддержанный релиз.
- [zooloo303/digi-roll](zooloo303--digi-roll.md) — hardware-graded DN2 OS 1.10D pattern/SysEx research; unknown struct versions are rejected.
- [pencilresearch/midi](pencilresearch--midi.md) — импортируемая CSV-карта CC/NRPN; firmware и device verification не установлены.
- [KnobKraft Orm](christofmuc--knobkraft-orm.md) — зрелая архитектура SysEx librarian; AGPL-3.0, совместимость DN2 не подтверждена.
- [xrcstrecords/syxgrid-digitone-ii](xrcstrecords--syxgrid-digitone-ii.md) — Проекты .dn2prj/.syx, Web MIDI, presets/kits/patterns; автор заявляет OS 1.10E/1.11/1.12. Совместимость: Digitone II явно указан.
- [elekloader/elekloader](elekloader--elekloader.md) — Формат модов, ядра устройств, SHARC DSP и документация разработчика. Совместимость: Digitone II OS 1.12 обозначен experimental.
- [nzimas/digirust](nzimas--digirust.md) — Исследование и патчер прошивки; feature guide и ограничения. Совместимость: Digitone II OS 1.12 по README.
- [naturarum/dn2-cfw](naturarum--dn2-cfw.md) — Digiwerk; docs/DEVELOPERS.md, DSP и firmware patches. Совместимость: Digitone II OS 1.12 по README.
- [complex-ping/overtone 1.6](complex-ping--overtone.md) — OS 1.12: SOPHIE, MACHINEDRUM, LOOP, THRU, inserts, followers, dual arps, GROOVE, slides и DSP-load UI.
- [Overtone Builder](complex-ping--overtone-site.md) — local browser build с exact stock/output hash.
- [armio/dn2-dt2-firmware-research](armio--dn2-dt2-firmware-research.md) — Исследование firmware, USB audio и sample storage; явные ограничения тестирования. Совместимость: Digitone II / Digitakt II; зависит от точного OS image.
- [prestonjames3/dn2-preset-manager](prestonjames3--dn2-preset-manager.md) — Preset Manager; README пока содержит только название и назначение. Совместимость: Digitone II; зрелость не установлена.
- [d-huck/libdigitone](d-huck--libdigitone.md) — Python-разбор SysEx patches, ссылки на notebook; ограничения декодирования. Совместимость: Первый Digitone; совместимость с II НЕ подтверждена.

Дата проверки: 2026-11-19. Все описания основаны на README авторов; код и оборудование не тестировались. Лицензии отдельно не проверены. Сведения о старых моделях не доказывают совместимость с текущей.

- [ElekLabs/digikit](eleklabs--digikit.md) — путь эмуляции штатной DN2 1.12; хеш официального SYX совпал, локальный UI-only запуск и 18 кадров проверены.
- [Drive: DN2 LXR-02 Engines v1.0](drive--digitone-ii-lxr02-engines.md) — статически проверенный OS 1.10E-derived SYX; заявлены четыре drum machines, но device-test отсутствует.
- [Drive: DN2 Song Mode Augmented](drive--digitone-ii-song-mode-augmented.md) — статически проверенный experimental OS 1.10E-derived SYX; автор не заявляет physical validation.
- [Drive: Tracker 16 beta](drive--tracker-16-beta.md) — закрытый Bitwig Note Grid tracker reference; archive не запускался и не является donor-кодом.

