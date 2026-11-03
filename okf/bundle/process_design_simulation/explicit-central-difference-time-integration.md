---
type: Model
title: explicit central-difference time integration
description: Explicit time integration used in ABAQUS/Explicit for dynamic sheet forming simulation, with stability limited by time increment.
tags: []
sources:
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Explicit time integration used in ABAQUS/Explicit for dynamic sheet forming simulation, with stability limited by time increment.

# Key facts

- The stable time increment must satisfy dt less than or equal to 2 divided by the highest system frequency; with damping the limit is reduced.[^R0389]
- The stable time increment can be approximated by the minimum element size divided by the dilatational wave speed.[^R0389]

# Equations

- $\Delta t \approx L_{min}/c_d, \quad c_d=\sqrt{(2\mu+\lambda)/\rho}$ — Approximate stable time step; L_min is minimum element size, c_d dilatational wave speed, lambda and mu Lame parameters, rho density.[^R0389]

# Related concepts

- [radial return algorithm](/process_design_simulation/radial-return-algorithm.md)
- [shell element](/process_design_simulation/shell-element.md)

[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 54, 55
