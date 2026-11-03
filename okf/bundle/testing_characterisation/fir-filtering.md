---
type: Operation
title: fir filtering
description: Finite impulse response lowpass filter applied over a sliding window to remove high-frequency noise from displacement or force signals.
tags: []
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Finite impulse response lowpass filter applied over a sliding window to remove high-frequency noise from displacement or force signals.

# Key facts

- FIR filtering removes frequencies above fc times the Nyquist frequency, with typical values N = 30 and fc = 0.05.[^R0011]
- The filter output has transient spikes in the first N points and a delay of N/2 datapoints, which is corrected by shifting the time vector; the result depends strongly on the user-chosen N and fc, usually found by trial and error.[^R0011]

# Related concepts

- [wiener filtering](/testing_characterisation/wiener-filtering.md)
- [nyquist frequency](/testing_characterisation/nyquist-frequency.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 36
