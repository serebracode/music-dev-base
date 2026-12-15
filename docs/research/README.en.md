# Research foundations for music software

[RU](README.md) | [EN](README.en.md)

This section turns selected material around DigiTool into an operating model for humans and AI agents. The full link archive, project history and search results remain in DigiTool; only sources that affect architecture, data, measurement or validation are promoted here.

## Working chain

| Layer | Question | Practical output |
| --- | --- | --- |
| Synthesis | Which controls shape a spectrum over time? | controlled generators and parameter ranges |
| Acoustic features | What can be measured reproducibly? | versioned feature vectors |
| Perception | Which differences are actually heard? | independent perceptual axes |
| Language | Which words are used, and are they stable across languages? | vocabulary with language, context and uncertainty |
| Audio-language | Can audio and free text share a representation? | retrieval/ranking, not causal proof |
| Device | How is a parameter encoded and transported? | firmware-specific MIDI/SysEx mapping |

Do not collapse these layers. An embedding score or spectral-centroid correlation does not prove that a listener experiences a parameter as “brightness”.

## Related directions

- [Sound visualization](sound-visualization.en.md) — signal, descriptor, performance-state and semantic/symbolic layers.

## Minimum record

Store audio checksum and capture settings; device, firmware and machine; synthesis parameters and mapping version; extractor commit and configuration; text, language and annotation instructions; human-test results separately from predictions; and provenance/licence for every asset.

## Agent rules

1. Start from the primary-source card and pin a version or commit.
2. Separate cited results, inference and hypothesis.
3. Do not invent semantic meaning for a numeric descriptor.
4. Do not treat translation as an equivalent label without validation.
5. Preserve dataset splits and avoid test leakage.
6. A public URL is not permission to copy a paper, dataset or code.
7. For Digitone II, verify firmware and evidence grade before reading or writing data.

## Deliberately not imported

The 448 unreviewed search hits, discussion stream, low-value mirrors, DigiTool branch history and 42 unresolved citation markers remain research leads rather than confirmed knowledge.

[Primary-source cards](../../sources/research-audio/README.en.md) · [Digitone II](../devices/digitone-ii/README.en.md)


## Biodata Sonification / Biofeedback

[Full research](biodata-sonification/README.en.md) — hardware paths, DSP, protocols, TrimUI Brick, integrations and source matrix.
