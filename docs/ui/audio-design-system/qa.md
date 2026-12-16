# Signal Lattice / verification

Checked in real headless Chromium: draggable route node, Play and Stop, keyboard adjustment of curve point, event toggle, and keyboard adjustment of the scope trace. All four compositions opened at widths 1366, 768 and 390 CSS px; none caused horizontal page overflow or JavaScript errors. Visually reviewed the four desktop screenshots and the narrow Patch Field view against the intended hierarchy. This is a browser specimen, not audio/DSP validation or physical-device testing. Figma import and a real TrimUI Brick remain outside this verification.

Reproduce from this directory:

```sh
python scripts/build_specimen.py --check
node scripts/smoke.cjs   # Playwright and local Chromium required
```

The test accepts `CHROMIUM=/path/to/chromium` and optional `PREVIEW_DIR` to save screenshots. It opens the local HTML as a file, with no external assets, no connector and no output sent to an audio device.
