---
type: Operation
title: explicit time integration
description: Time integration for short-duration dynamic problems such as sheet forming, requiring small time steps set by wave speed.
tags: []
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Time integration for short-duration dynamic problems such as sheet forming, requiring small time steps set by wave speed.

# Key facts

- Explicit integration gives uncoupled equations with a lumped mass matrix but requires a time step limited by wave propagation speed and smallest element size.[^R0147]
- Mass scaling increases density of small elements to avoid short time steps but introduces artificial dynamic effects that must be monitored.[^R0147]

# Equations

- $\Delta t = l_{min}/c = l_{min}\sqrt{\rho/E}$ — Critical time step: l_min minimum element length, c speed of sound, rho density, E Young's modulus.[^R0147]

# Related concepts

- [implicit time integration](/process_design_simulation/implicit-time-integration.md)
- [mass scaling](/process_design_simulation/mass-scaling.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 35, 45
