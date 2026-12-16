# Signal Lattice

A reusable music-interface design system: four screen grammars, 16 component contracts, layout proportions, editable vector primitives and a self-contained interaction specimen.

[Specimen](index.html) · [Preview](preview.svg) · [Token values](tokens.json) · [Component contracts](components.json) · [Layout recipes](layouts.json) · [Figma reconstruction and agent prompt (RU)](figma-agent.md) · [Screen measurements and sources (RU)](measurements.md)

Download and open `index.html` in a browser. The demo uses synthetic data and does not produce audio. Its themes are not interchangeable skins: choose a grammar based on the musical action.

- **Paper / Patch Field:** sparse routing geometry, neutral paper, small red action marks, 74:26 field/inspector.
- **Chalk / Contour Phrase:** restrained framing, editable pitch trajectories and a right-hand control area, 70:30.
- **Slate / Step Matrix:** cool low-chroma background, light rectangular events, persistent beat and keyboard, 72:28.
- **Ember / Resonance Monitor:** warm dark instrument, separate reference grid and trace, 65:35.

Start with a state-bearing canvas and build its local operations, inspector and transport. Keep labels and tick geometry stable as the canvas grows. On narrow screens reflow the inspector below the active field rather than scaling the whole desktop interface. The original source remains [Frond Grid](../../../sources/ui/frond-grid.md), reuse D. No original screenshots, marks, code, fonts, presets or audio are redistributed. Figma is a documented build target, not a published file. For verification and commands see the [main guide](README.md) and [QA](qa.md).
