# R36S — аппаратные ревизии, клоны и DTB

`R36S` — не гарантированно единая плата. Встречаются разные PCB, панели, аудиотракты и USB-конфигурации; часть устройств продаётся как несовместимые клоны. Выбор образа начинается с идентификации платы, а не с надписи на коробке.

## Что записать до эксперимента

| Поле | Нужное свидетельство |
| --- | --- |
| PCB и панель | фото/маркировка и исходный DTB |
| исходная система | образ, release, kernel, libc; копия BOOT/DTB/boot.ini |
| звук | `aplay -l`, `arecord -l`, codec, output route |
| USB | факт host/gadget на выбранном образе и кабеле |
| ввод | buttons/axes, dead zones, Fn |

[dArkOSRE-R36](../../../sources/platforms/handheld-linux/r36s--darkosre.md) показывает несколько идентификаторов плат с разными статусами. [ArkOS4Clone](../../../sources/platforms/handheld-linux/r36s--arkos4clone.md) и [Arch R](../../../sources/platforms/handheld-linux/r36s--arch-r.md) дают варианты работы с DTB. Сообщение об OTG — лишь [community report](../../../sources/platforms/handheld-linux/r36s--otg-reddit.md), не универсальная диагностика.

## Безопасная практика

Сохранить штатную microSD как эталон и тестировать на отдельной карте. Не подменять DTB «наугад»: неверный файл может лишить устройство экрана, ввода, SD или USB. [Набор USB-gadget fixtures](../../../sources/platforms/handheld-linux/r36s--usb-gadget-fixtures.md) — reference для одного окружения, а не материал для прямого копирования firmware/DTB.
