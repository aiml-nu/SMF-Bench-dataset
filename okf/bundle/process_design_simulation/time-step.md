---
type: Property
title: time step
description: Stable time increment of an explicit finite element solver, which limits the simulation cost and depends on material density and stiffness.
tags: []
sources:
- id: R0155
  resource: /references/R0155.md
  title: Virtual Die Tryout of Miniature Stamping Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stable time increment of an explicit finite element solver, which limits the simulation cost and depends on material density and stiffness.

# Key facts

- In explicit dynamic finite element analysis the stable time step is proportional to the square root of the material density divided by Young's modulus, so it increases when density is raised.[^R0155]

# Equations

- $\Delta t \propto \sqrt{\frac{\rho}{E}}$ — Stable time step Δt is proportional to the square root of density ρ divided by Young's modulus E of the blank sheet.[^R0155]

# Related concepts

- [mass scaling](/process_design_simulation/mass-scaling.md)
- [explicit finite element method](/process_design_simulation/explicit-finite-element-method.md)

[^R0155]: Virtual Die Tryout of Miniature Stamping Parts (2003), p. 4
