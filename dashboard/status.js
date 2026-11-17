window.MUSIC_DEV_BASE_STATUS = {
  updated: "2026-11-17",
  monitoredSources: 77,
  areas: [
    { title: "Интерфейсы музыкального ПО", status: "documented", note: "Desktop, web и firmware patterns; источник и выбор стека есть.", href: "../docs/ui/README.md" },
    { title: "Digitone II", status: "documented", note: "Документация, SysEx и исследовательские проекты разделены по источникам.", href: "../docs/devices/digitone-ii/README.md" },
    { title: "MPC One G2 / MPC OS", status: "needs-test", note: "SDK и VST2-путь описаны; G2 compatibility требует проверки на устройстве.", href: "../docs/devices/mpc-one-g2/plugin-development.md" },
    { title: "SP-404MKII", status: "documented", note: "Официальный слой и альтернативные OS layers отделены друг от друга.", href: "../docs/devices/sp-404mkii/alternative-firmware.md" },
    { title: "MOTU M2", status: "documented", note: "USB audio и измерительный слой собраны как отдельный профиль.", href: "../docs/devices/motu-m2/README.md" },
    { title: "Handheld Linux", status: "open", note: "RG353V built-in mic на Linux ожидает воспроизводимый аппаратный WAV-тест.", href: "../docs/platforms/handheld-linux/mic-validation.md" }
  ],
  openItems: [
    { id: "MIC-RG353V-001", kind: "Нужен тест на устройстве", title: "Встроенный микрофон RG353V под Linux", detail: "Нужны модель, OS image, kernel, ALSA route, команда, WAV и прослушанный результат.", href: "../docs/platforms/handheld-linux/mic-validation.md" },
    { id: "MPC-G2-VST", kind: "Нужен тест на устройстве", title: "Внешние VST2-плагины на MPC One G2", detail: "Документированный SDK-процесс не заменяет успешную установку и нагрузочный тест именно на G2.", href: "../docs/devices/mpc-one-g2/plugin-development.md" },
    { id: "SOURCE-LICENSES", kind: "Нужна сверка перед переносом", title: "Лицензии кода, firmware и ассетов", detail: "Карточка источника не даёт автоматического права копировать код, PDF, firmware или графику.", href: "../CONTRIBUTING.md" }
  ]
};