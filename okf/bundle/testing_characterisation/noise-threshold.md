---
type: Property
title: noise threshold
description: Minimum displacement increment that can be distinguished from instrument noise and therefore counted as a real intermittent event.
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

Minimum displacement increment that can be distinguished from instrument noise and therefore counted as a real intermittent event.

# Key facts

- Instrument noise under 200 uN elastic load is Gaussian about zero with standard deviation 0.23 nm for the TI-950 and 0.19 nm for the PI-85; the higher value is used as the standard.[^R0011]
- The resulting noise threshold valid for all experiments is 0.165 nm, and the point-to-point resolution is 0.006 nm.[^R0011]
- An event is retained only if the displacement shift exceeds half the width of the noise envelope (mean plus or minus 2 sigma) before and after the event.[^R0011]

# Related concepts

- [data acquisition rate](/testing_characterisation/data-acquisition-rate.md)
- [wiener filtering](/testing_characterisation/wiener-filtering.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 40, 41
