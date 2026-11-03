---
type: Model
title: static explicit finite element analysis
description: Quasi-static FE approach with no iteration per step, always proceeding in time but without checking equilibrium, so errors can accumulate.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Quasi-static FE approach with no iteration per step, always proceeding in time but without checking equilibrium, so errors can accumulate.

# Key facts

- Static explicit schemes never need convergence iteration, so they can pass through bifurcation or instability points that implicit methods cannot solve.[^R0578]
- The penalty of the static explicit approach is that equilibrium is not checked, so a small error can rapidly deteriorate the solution.[^R0578]

# Related concepts

- [static implicit finite element analysis](/process_design_simulation/static-implicit-finite-element-analysis.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3
