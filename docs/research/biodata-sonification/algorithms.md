# Biodata Sonification: algorithms and DSP

## Signal path

ISR/timer/ADC task captures raw samples with monotonic timestamps. A bounded queue transfers them to a feature task. The audio callback never waits on the sensor and never performs allocations.

## Features

For a window (W): mean, standard deviation, range, slope, median/MAD, zero/threshold crossings, event count and inter-event intervals. Store window length and sample rate with every feature record.

```
baseline = EMA(raw, alpha)
residual = raw - baseline
scale = max(MAD(residual), epsilon)
trigger = abs(residual) > k * scale
event = trigger && hysteresis_ok && debounce_ok && refractory_expired
```

Use a median/MAD path for outliers; use EMA only when latency is more important than robust rejection. Clamp before mapping, and make calibration explicit.

## Musical policies

- note mode: event → note-on, timer → note-off; panic on disconnect;
- CC mode: feature → 0..127 with rate limit and deadband;
- pitch bend: feature → signed 14-bit with centre calibration;
- generative mode: window features choose scale degree, velocity, Euclidean density and ratchet; use deterministic seed and log it;
- replay mode: raw CSV/JSON drives exactly the same policy as live input.

Test vectors: constant signal, step, ramp, sine/noise, open/short electrode, 50/60 Hz interference, dropped timestamps and reconnect. Expected outputs are event counts, latency bounds, no NaN and stable note-off behavior—not a claim about a living organism.
