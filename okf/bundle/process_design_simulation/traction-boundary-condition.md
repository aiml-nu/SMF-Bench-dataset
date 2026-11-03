---
type: Practice
title: traction boundary condition
description: Force (stress) boundary condition on a plate edge, prescribing surface tractions or internal membrane forces via the stress vector and outward unit normal.
tags: []
sources:
- id: R0121
  resource: /references/R0121.md
  title: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Force (stress) boundary condition on a plate edge, prescribing surface tractions or internal membrane forces via the stress vector and outward unit normal.

# Key facts

- A force boundary condition prescribes the stress vector times the unit exterior normal equal to the given surface traction, specified as force per unit area, not integrated through thickness.[^R0121]
- In structural design the traction condition is often written with internal membrane forces, p_n = q-hat = t-hat times h, which is used more often when the wall construction is inhomogeneous.[^R0121]
- Mixed displacement-traction conditions such as roller supports and symmetry lines prescribe displacement in one direction and force in the other.[^R0121]

# Equations

- $\boldsymbol{\sigma}\mathbf{n}=\hat{\mathbf{t}}$ — Traction boundary condition: stress vector times unit normal equals prescribed traction[^R0121]

# Related concepts

- [displacement boundary condition](/process_design_simulation/displacement-boundary-condition.md)
- [plane stress](/plasticity/plane-stress.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 7, 8
