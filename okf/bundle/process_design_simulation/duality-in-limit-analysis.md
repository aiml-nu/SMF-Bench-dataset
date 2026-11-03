---
type: Model
title: duality in limit analysis
description: Static and kinematic principles of limit analysis are dual optimisation problems whose optima give the same collapse multiplier.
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

Static and kinematic principles of limit analysis are dual optimisation problems whose optima give the same collapse multiplier.

# Key facts

- The static collapse multiplier equals the kinematic collapse multiplier under weak conditions, forming a saddle point of the internal energy function.[^R0051]

# Equations

- $\sup_{\sigma\in B}\inf_{u\in C}a(\sigma,u)=\inf_{u\in C}\sup_{\sigma\in B}a(\sigma,u)$ — Duality equality between static (sup over stresses) and kinematic (inf over velocities) formulations; B admissible stresses, C normalized velocities.[^R0051]

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [limit analysis theorems](/process_design_simulation/limit-analysis-theorems.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 43, 55
