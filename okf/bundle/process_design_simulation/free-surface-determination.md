---
type: Operation
title: free surface determination
description: Iterative computation of the actual workpiece shape including lateral spread in steady-state rolling, using flow lines.
tags: []
sources:
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Iterative computation of the actual workpiece shape including lateral spread in steady-state rolling, using flow lines.

# Key facts

- Lateral spread (parasitic widening) occurs in rolling under the rolls, and the actual part shape can only be predicted accurately if spread is included.[^R0580]
- In the iterative method a velocity field is solved on the current domain, a new free surface is found by constructing flow lines from the entry boundary, and the process repeats until the domain stops changing.[^R0580]
- A slab of 0.2 m thickness and 1 m width reduced by 30% was used as an example, with K = 100 MPa s^m, m = 0.1, friction alpha = 0.5 and p = 0.1.[^R0580]

# Equations

- $J(a)=\int_{\partial\Omega_F}(v\cdot n)^2\,dS$ — Functional whose minimum (zero) defines the free surface; v is velocity, n the surface normal, a the free-surface parameters.[^R0580]

# Related concepts

- [rolling](/process_design_simulation/rolling.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 9, 10
