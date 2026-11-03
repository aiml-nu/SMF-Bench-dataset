---
type: Property
title: effective strain rate
description: Strain rate measure for cylinder and slab compression that depends on die speed and current height.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strain rate measure for cylinder and slab compression that depends on die speed and current height.

# Key facts

- In cylinder compression the redefined effective strain rate equals die speed divided by current height, so it grows during the stroke at constant die speed.[^R0317]
- To hold strain rate constant, the compression speed must be reduced throughout the stroke; modern simulators can do this up to about 300 1/s.[^R0317]
- In light-pass rolling the effective strain rate at the surface reaches about 4 1/s while on the slab axis it is about 0.04 1/s.[^R0317]

# Equations

- $\dot\varepsilon=\frac{v_s}{h}$ — effective strain rate with die speed vs and current height h[^R0317]

# Related concepts

- [cylinder compression](/testing_characterisation/cylinder-compression.md)
- [homogeneous slab compression](/plasticity/homogeneous-slab-compression.md)
- [through-thickness strain rate in rolling](/rate_temperature/through-thickness-strain-rate-in-rolling.md)
- [effective strain](/plasticity/effective-strain.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 119, 120, 379
