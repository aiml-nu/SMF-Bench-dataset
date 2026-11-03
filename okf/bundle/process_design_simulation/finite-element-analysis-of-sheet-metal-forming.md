---
type: Test Method
title: finite element analysis of sheet metal forming
description: Explicit dynamic FE simulation used to validate multistage box drawing plans, with blank as shell, tools as rigid bodies.
tags: []
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Explicit dynamic FE simulation used to validate multistage box drawing plans, with blank as shell, tools as rigid bodies.

# Key facts

- Dynamic explicit solvers are generally preferred over static implicit solvers for deep drawing due to convergence difficulties with implicit solvers.[^R0402]
- Stable time increment is Δt = l/c, with c = sqrt(E/ρ); for a 1 mm element in steel it is about 2e-7 s.[^R0402]
- Mass scaling can increase the stable time increment but enhances inertia effects and must be used with caution; a mass scaling factor of 25 gives a 5-fold increase.[^R0402]
- Friction coefficients in deep drawing reported experimentally vary from 0.015 to 0.45; high values can cause sticking and convergence problems.[^R0402]

# Equations

- $\Delta t = \frac{l}{c}, \quad c = \sqrt{E/\rho}$ — stable time increment, l minimum element length, c wave speed, E Young's modulus, rho density[^R0402]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [mass scaling](/process_design_simulation/mass-scaling.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 144, 145, 147, 150
