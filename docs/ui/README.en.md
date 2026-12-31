# Music-software interfaces

[RU](README.md) | [EN](README.en.md)

This section classifies interfaces by their **interaction environment**, not visual decoration. A desktop/mobile application or plug-in and an embedded hardware firmware UI have distinct input models, screen constraints, memory budgets and musician expectations.

## Design systems

[![Signal Lattice music-interface design system](audio-design-system/preview.svg)](audio-design-system/README.en.md)

[**Signal Lattice**](audio-design-system/README.en.md) is a measured-reference design system for music software: 16 component contracts, four screen recipes, tokens, editable vector primitives, an [interactive specimen](audio-design-system/index.html) and a [Figma and agent playbook](audio-design-system/figma-agent.md).

## Map

- [MPC touchscreen UI: Skin Studio and screen references](mpc-touchscreen-patterns.md)
- [Sound visualization: measurement, semantics and state](../research/sound-visualization.en.md)
- [Environment model and architecture choice](interaction-model.md)
- [Firmware UI patterns](firmware-patterns.md)
- [Norns interaction patterns](norns-patterns.md)
- [UI stack selection](stack-selection.md)
- [Modular panels and spatial audio](modular-panels-and-spatial-audio.md)
- [Frond Grid: working patterns for musical-state visualization](frond-grid-state-visualization.en.md)
- [AI agent skills for software and UI](../agent-skills/README.en.md)
- [Primary-source catalog](../../sources/ui/README.en.md)

## Selection rule

First define the controller and performance context: mouse/keyboard/assistive technology, touch, or encoders/pads/buttons with a small fixed display. Only then select a graphics layer and visual style.

Desktop/plugin UIs can use system patterns, windows, keyboard navigation and dense visualization. Firmware prioritizes motor memory, explicit focus/edit state, predictable encoder assignments and safe recovery. Bridge UIs (such as MPC Plugin Builder UI or a companion app) should preserve parameter semantics; they do not need to duplicate a screen literally.

## Status

This is an original synthesis of primary documentation and a research report, revised on 2026-11-17. It contains no copied code, SDK, firmware or graphic assets. Platform-specific claims are linked to source cards; device behavior needs separate hardware testing.

