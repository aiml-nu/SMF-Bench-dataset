---
type: Property
title: max shear stress factor
description: Ratio of the maximum shear stress in a cross section to the average shear stress caused by a shear force.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of the maximum shear stress in a cross section to the average shear stress caused by a shear force.

# Key facts

- The max shear stress factor is the ratio of the maximum cross-section shear stress to the average shear stress, computed for a unit shear load in each principal direction.[^R0077]

# Equations

- $\mu_1=\frac{\max|\tau(1)|}{\frac{1}{A}\int_A|\tau(1)|\,dA}$ — Max shear stress factor for shear in x1; tau(1) is the resultant shear stress from a unit force in x1 and A the area.[^R0077]

# Related concepts

- [beam cross section properties](/process_design_simulation/beam-cross-section-properties.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 771
