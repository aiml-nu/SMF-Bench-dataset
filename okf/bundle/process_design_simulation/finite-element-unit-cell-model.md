---
type: Test Method
title: finite element unit cell model
description: Simulation of a periodic section of a plate with a sinusoidal thickness imperfection, used to study necking of dynamically stretched sheets under plane strain.
tags: []
sources:
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulation of a periodic section of a plate with a sinusoidal thickness imperfection, used to study necking of dynamically stretched sheets under plane strain.

# Key facts

- The unit cell uses a sinusoidal thickness imperfection with normalised amplitude 0.2 percent and quarter-symmetry, meshed with four-node reduced-integration plane strain elements of about 25 by 25 micrometres.[^R0341]
- Necking strain is measured in the thickest element of the cell when the rate of equivalent strain in that element reaches 10 to the power minus 3 per second, the start of unloading at the cell ends.[^R0341]

# Equations

- $h=\frac{h_0}{2}-\frac{\delta}{2}\left(1+\cos\frac{2\pi X}{L_0}\right)$ — Sinusoidal thickness imperfection of the unit cell; h0 initial thickness, delta imperfection amplitude, L0 cell length, X coordinate.[^R0341]

# Related concepts

- [dynamic necking](/formability_failure/dynamic-necking.md)
- [critical cell size](/formability_failure/critical-cell-size.md)
- [inertia effect](/formability_failure/inertia-effect.md)

[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 22, 24
