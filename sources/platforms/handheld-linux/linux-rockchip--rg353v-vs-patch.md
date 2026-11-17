# Linux Rockchip RG353V/VS patch

- **URL:** https://lists.infradead.org/pipermail/linux-rockchip/2022-October/035264.html
- **Автор / организация:** Chris Morgan / linux-rockchip
- **Тип:** patch discussion
- **Раздел и теги:** handheld Linux, RG353V, microphone, PCB, ALSA
- **Задача:** уточнить наличие, маршрут и фактическую работу built-in microphone RG353V.
- **Краткое содержание:** RG353V/VS differences и mono speaker via PMIC internal amplifier; не микрофонная распиновка.
- **Статус знаний:** по документации / пользовательскому материалу
- **Доступность:** публичный источник
- **Дата проверки:** 2026-11-17
- **Способ и результат проверки:** источник прочитан; фото, код и hardware самостоятельно не запускались/не измерялись.
- **Версия / tag / commit:** не применимо или живая страница
- **Лицензия / условия:** не копировать фото, текст или code без отдельной проверки прав; для Reddit-фото права на републикацию не установлены.
- **Язык / платформы / зависимости:** RG353V; конкретная OS только если прямо указана.
- **Устройство / прошивка / транспорт:** см. краткое содержание; не обобщать на RG353VS или другие images.
- **Связанные записи:** [hardware forensics](../../../docs/platforms/handheld-linux/hardware-forensics.md), [MIC-RG353V-001](../../../docs/platforms/handheld-linux/mic-validation.md)

## Ограничения и следующий шаг

Источник фиксирует ровно описанный уровень доказательства. Следующий шаг — независимый raw-WAV test с model/revision/OS/kernel/ALSA state и измерениями.
