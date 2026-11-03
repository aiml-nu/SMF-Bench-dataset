---
type: Equation
title: equation of virtual work
description: Balance between work by external loads and internal stresses for an equilibrium stress set and an independent compatible strain-rate set; basis of limit analysis theorems.
tags: []
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Balance between work by external loads and internal stresses for an equilibrium stress set and an independent compatible strain-rate set; basis of limit analysis theorems.

# Key facts

- The equilibrium set and the compatible set are independent and need not describe the actual state for the virtual work equation to hold.[^R0051]

# Equations

- $\int_V b_i u_i\,dV+\int_S t_i u_i\,dS=\int_V \sigma_{ij}\dot\varepsilon_{ij}\,dV$ — Principle of virtual work: body force b, surface traction t, velocity u, stress sigma, strain-rate epsilon-dot.[^R0051]

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [limit analysis theorems](/process_design_simulation/limit-analysis-theorems.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 31, 32
