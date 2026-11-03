---
type: Practice
title: convergence criteria in sheet forming FEM
description: Criteria used to judge equilibrium convergence of the iterative FE solution, based on a residual force norm and a displacement-correction norm.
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

Criteria used to judge equilibrium convergence of the iterative FE solution, based on a residual force norm and a displacement-correction norm.

# Key facts

- Convergence requires the displacement correction norm Nf to be below about 1e-5 and the residual force Re to be below 1e-3 times the norm of the external forces.[^R0578]
- A zero displacement correction only indicates a local minimum of the residual, so a residual force check is preferred to confirm equilibrium.[^R0578]

# Equations

- $N_f = \frac{\|\delta u\|}{\|u\|}$ — Fractional displacement-correction norm; delta u is the iteration correction and u the nodal displacement vector.[^R0578]

# Related concepts

- [consistent full set algorithm](/process_design_simulation/consistent-full-set-algorithm.md)
- [line search](/process_design_simulation/line-search.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 32
