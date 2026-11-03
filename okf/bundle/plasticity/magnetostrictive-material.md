---
type: Material
title: magnetostrictive material
description: Material node for linear magnetostriction, with elastic and coupling matrices in strain-magnetization or stress-magnetization form.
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

Material node for linear magnetostriction, with elastic and coupling matrices in strain-magnetization or stress-magnetization form.

# Key facts

- Magnetostrictive material properties use strain-magnetization form (compliance matrix and coupling matrix) or stress-magnetization form (elasticity matrix and coupling matrix).[^R0077]
- Without an active magnetostriction coupling the node behaves like a linear elastic material and the magnetostrictive effect is excluded.[^R0077]
- The piezomagnetic coupling matrix for magnetostrictive materials is entered in Voigt order xx, yy, zz, yz, xz, xy, which is the common convention for these materials.[^R0077]
- Density is required for dynamic analysis and for computing mass forces and mass properties.[^R0077]

# Related concepts

- [linear elastic material](/plasticity/linear-elastic-material.md)
- [piezoelectric material](/plasticity/piezoelectric-material.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 448, 449, 450
