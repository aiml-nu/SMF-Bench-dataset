---
type: Operation
title: virtual crack extension method
description: Finite element technique that evaluates the J-integral by virtually shifting the crack front without changing the stress state, implemented in LS-PrePost.
tags: []
sources:
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Finite element technique that evaluates the J-integral by virtually shifting the crack front without changing the stress state, implemented in LS-PrePost.

# Key facts

- The virtual crack extension method converts the contour J-integral into a surface integral by a virtual shift of the crack front in the crack direction.[^R0056]
- In the DENT simulations, Belytschko-Tsay shell elements were used with duplicated nodes modelling the fatigue crack, and a structured mesh around the crack tip.[^R0056]

# Related concepts

- [J-integral](/formability_failure/j-integral.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 5
