# MPC Sample: alternative software and research

[RU](README.md) | [EN](README.en.md)

Updated 2026-11-20. This is a separate **MPC Sample** profile, not MPC One G2. No finding transfers to a neighbouring model without separate firmware, architecture and hardware validation.

## Project map

| Project | Role | Licence / reuse | Research value |
| --- | --- | --- | --- |
| [Rhythmer OS](../../../sources/devices/akai/jazzyrhythmer--mpc-sample-rhythmer-os.md) | groovebox/application layer | mixed/copyleft | generative engines, sound visualization and source locks |
| [Melodee](../../../sources/devices/akai/keremimo--melodee-sample.md) | 16-track groovebox and plug-in host | AGPL-3.0-only / B | sequencing, sampling, song/looper, UI and VST3/LV2/CLAP/Open MPC/VST2 hosting |
| [SampQOL OS](../../../sources/devices/akai/snarebes--sampqol-os.md) | SD-card QOL mod | closed custom licence / D | stock-workflow extensions, mixer, chopping, project safety and control mapping |
| [MiniMod](../../../sources/devices/akai/ioma8--mpc-minimod.md) | Rust mod and converter research | MIT / A | sample/DSP workflow, tests, hypotheses, device probes and project formats |

All projects are unofficial and require an exact target-firmware match. This knowledge base does not confirm physical-device installation or operation.

## Rhythmer OS

The project documents a 16-track pattern model, Melodee/sample-base sampling and sequencing, upstream VST2/VST3 hosting, 22 instrument entries, 36 Rhythmer Kits, 2,888 sound selections, GEN8, Acid and Break workflows, and a native 320×240 UI.

Software verification covers audio tests, plug-in state, navigation, previews, text fit, patterns, kits and source hashes. It does not establish physical display, controls, latency, USB, storage, recovery or acoustic output.

Its [sound-visualization study](../../research/sound-visualization.en.md) is particularly valuable: engine-specific geometric sculptures react to musical state but are explicitly not spectra, waveforms or per-pad meters. Signal QA is kept separate.

The root is AGPL-3.0, with mixed AGPL/GPL/MIT/OFL and asset-specific terms. Treat it as copyleft/conditional, not a single permissive donor. Do not archive release images, sound banks or device dumps here.

[Akai sources](../../../sources/devices/akai/README.en.md) · [Software examples](../../software-examples/README.en.md) · [MPC One G2](../mpc-one-g2/README.en.md)
