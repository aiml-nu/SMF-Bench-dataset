---
type: Property
title: amplitude resolution
description: Smallest voltage step of a digitised signal, set by bit depth.
tags: []
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Smallest voltage step of a digitised signal, set by bit depth.

# Key facts

- On a 10 V range, an 8-bit digitiser gives 256 divisions and about 0.039 V resolution, while a 12-bit digitiser gives 4096 steps and about 0.0024 V resolution.[^R0025]

# Equations

- $\Delta V=\frac{V_{range}}{2^{n}}$ — Minimum voltage resolution for an n-bit digitiser over a voltage range V_range[^R0025]

# Related concepts

- [ultrasonic digitiser](/testing_characterisation/ultrasonic-digitiser.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 66
