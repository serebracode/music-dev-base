# Overtone 1.6 for Digitone II

Reviewed 2026-11-19 at release 1.6 and commit `8e56e1b1db1f32a8a69d4a8055e0d57ea4296035`.

Overtone is unofficial custom firmware for **Digitone II OS 1.12**. The user supplies Elektron's original OS ZIP; the browser or Python patcher creates a verified `.syx`. No Elektron firmware is redistributed.

It adds four machines, SOPHIE, MACHINEDRUM, LOOP and THRU, per-track inserts, two envelope followers, two arp/modulation layers, MIDI-track modulation, GROOVE timing, instant pattern switching, parameter slides, live knob-value display and a DSP LOAD screen.

## Important boundaries

- OS 1.12 only; the patcher refuses any other input.
- The builder checks both the stock and exact output SHA-256.
- Project files stay in Elektron's format, but Overtone stores extra state in otherwise unused values. Opening those projects on stock OS is untested.
- GROOVE replaces swing, and Overbridge only understands stock names/ranges.
- Heavy machines and pre-filter inserts can exhaust voice/DSP budget.
- The README explicitly reports a hardware pass for Overtone 1.4; it does not make the same complete-device-pass claim for exact 1.6.

Normal installation uses Elektron Transfer over USB. Recovery uses the Startup Menu and stock OS 1.12 over DIN MIDI; USB is not available in that bootloader path.

Overtone is AGPL-3.0-or-later because its patcher includes dnfw. Treat it as a copyleft/reference source, not a permissive donor for a closed product.

[Full Russian technical map](overtone.md) · [Repository](../../../sources/devices/elektron/complex-ping--overtone.md) · [Builder](../../../sources/devices/elektron/complex-ping--overtone-site.md)
