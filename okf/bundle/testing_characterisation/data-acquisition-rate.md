---
type: Property
title: data acquisition rate
description: Number of force and displacement datapoints recorded per second; it sets the time resolution and the maximum experiment length for a given storage capacity.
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

Number of force and displacement datapoints recorded per second; it sets the time resolution and the maximum experiment length for a given storage capacity.

# Key facts

- Most experiments were recorded at a data acquisition rate between 800 Hz and 8 kHz, a compromise between data granularity and experiment duration; 800 Hz allows 250 s of uninterrupted acquisition.[^R0011]
- A high-throughput raw-voltage setup reached up to 2 million samples per second, but caused quantisation at high rates and very large files requiring significant computing power.[^R0011]

# Related concepts

- [noise threshold](/testing_characterisation/noise-threshold.md)
- [nyquist frequency](/testing_characterisation/nyquist-frequency.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 29, 32
