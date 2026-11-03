---
type: Operation
title: meshfree method
description: Discretization of a domain by nodes without element connectivity, so large mesh distortion in sheet forming does not degrade solution accuracy.
tags: []
sources:
- id: R0153
  resource: /references/R0153.md
  title: Die shape design optimization of sheet metal stamping process using meshfree method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Discretization of a domain by nodes without element connectivity, so large mesh distortion in sheet forming does not degrade solution accuracy.

# Key facts

- Meshfree methods are attractive for metal stamping because the solution is not sensitive to mesh distortion, which conventional finite elements struggle with under large sheet deformation.[^R0153]
- The workpiece in the example was represented by 183 reproducing kernel particles with three particles through the thickness, and the rigid die by 65 piecewise linear segments.[^R0153]

# Related concepts

- [reproducing kernel particle method](/process_design_simulation/reproducing-kernel-particle-method.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [elastoplasticity finite deformation](/plasticity/elastoplasticity-finite-deformation.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 3, 4, 15
