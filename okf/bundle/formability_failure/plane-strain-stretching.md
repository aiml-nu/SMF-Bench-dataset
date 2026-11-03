---
type: Operation
title: plane strain stretching
description: Stretching of a sheet or plate with zero strain in the transverse direction, used as the loading state for necking analysis.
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

Stretching of a sheet or plate with zero strain in the transverse direction, used as the loading state for necking analysis.

# Key facts

- In the analysis the velocity field in the stretching direction is linear in position with constant strain rate, and the transverse strain rate is set by incompressibility while the out-of-plane strain is zero.[^R0341]

# Equations

- $\dot{\varepsilon}_{xx}=\frac{\dot{\varepsilon}^0_x}{1+\dot{\varepsilon}^0_x t}$ — Strain rate in the stretching direction x at time t, where epsilon-dot_x^0 is the constant initial strain rate and t is time.[^R0341]
- $\dot{\varepsilon}_{yy}=-\frac{\dot{\varepsilon}^0_x}{1+\dot{\varepsilon}^0_x t}$ — Transverse strain rate from incompressibility; equal and opposite to the stretching-direction rate, with zero out-of-plane strain rate.[^R0341]

# Related concepts

- [necking strain](/formability_failure/necking-strain.md)
- [dynamic necking instability](/formability_failure/dynamic-necking-instability.md)

[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 38, 39
