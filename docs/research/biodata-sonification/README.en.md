# Biodata Sonification / Biofeedback & Generative Instruments

Technical research for reproducible biodata measurement and musical mapping. It separates active conductance/resistance circuits, passive high-impedance differential voltage measurement and acoustic contact sensors. A plant signal is not assumed to be an organism's “sound”; the musical result is defined by a documented mapping and generator.

## Research map

- [Hardware, source matrix and conclusions](README.md)
- [Algorithms and DSP](algorithms.md)
- [Ordinary TrimUI Brick feasibility](brick.md)
- [Digitone II, SP-404MKII, MPC One G2 and Ableton integrations](integrations.md)
- [Source matrix](source-matrix.md)

## Core architecture

`electrodes → protected input → ADC/timer → timestamped raw stream → calibration/filter → feature window → mapping/event policy → MIDI/OSC/CV/audio`

Store raw timestamped data, calibration and dropped-event information. Keep sensor ingest, DSP and audio rendering on separate queues/threads. Direct sonification and generative mode must be compared on the same recordings.

## Safety and evidence

Use battery-powered low-voltage hardware and appropriate input protection. Do not connect electrodes to mains equipment or treat this as medical instrumentation. Do not publish proprietary firmware, dumps, manuals or samples without permission. README claims still require pinned commits, file/function review, licence checks and control experiments.

[Русская версия](README.md)
