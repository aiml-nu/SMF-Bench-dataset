---
type: Model
title: explicit finite element analysis
description: Explicit time-integration FE formulation chosen for spinning because it handles contact, plasticity and large deformation without convergence problems from instability.
tags: []
sources:
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Explicit time-integration FE formulation chosen for spinning because it handles contact, plasticity and large deformation without convergence problems from instability.

# Key facts

- Implicit dynamic solvers can have convergence problems with instabilities such as wrinkling, whereas explicit formulations cope well with non-linearity using small time steps.[^R0387]

# Related concepts

- [mass scaling](/process_design_simulation/mass-scaling.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 4
