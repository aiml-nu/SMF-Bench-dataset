---
type: Operation
title: upwind finite difference scheme for wave-like transport
description: Numerical scheme that identifies wave speed sign at each node and applies upwind differencing, with time step set by wave, diffusion and source stability limits.
tags: []
sources:
- id: R0008
  resource: /references/R0008.md
  title: Microstructure in plasticity without nonconvexity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical scheme that identifies wave speed sign at each node and applies upwind differencing, with time step set by wave, diffusion and source stability limits.

# Key facts

- The upwind direction is chosen at each grid point from the sign of the local wave velocity, and the time step is the minimum of wave, diffusion and source constraints.[^R0008]

# Related concepts

- [dislocation transport](/hardening_microstructure/dislocation-transport.md)
- [mesh convergence in plasticity simulation](/process_design_simulation/mesh-convergence-in-plasticity-simulation.md)

[^R0008]: Microstructure in plasticity without nonconvexity (2016), p. 8, 9, 10
