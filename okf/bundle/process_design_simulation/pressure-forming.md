---
type: Operation
title: pressure forming
description: Forming where a uniform normal pressure is applied to the sheet surface, used in hydroforming or to support the sheet in deep drawing.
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

Forming where a uniform normal pressure is applied to the sheet surface, used in hydroforming or to support the sheet in deep drawing.

# Key facts

- Applied pressure acts normal to the workpiece giving an even distribution of normal stress, which reduces local concentration of plastic flow and helps prevent necking, unlike two-die stamping that applies force only along die movement.[^R0153]
- Pressure load direction depends on displacement, so its stiffness is non-symmetric and its sensitivity is computed in a parametric space to avoid curvature terms.[^R0153]

# Equations

- $\ell_u(z;\delta z)=\int_{\Gamma_p} p\,\delta z^T R\, \dot{x}\, d\xi$ — Linearized pressure load in parametric form, where p is the constant pressure, R is the rotation matrix, and x-dot is the derivative of the boundary point with respect to the parameter xi.[^R0153]

# Related concepts

- [die shape design optimization](/process_design_simulation/die-shape-design-optimization.md)
- [necking](/formability_failure/necking.md)
- [elastoplasticity finite deformation](/plasticity/elastoplasticity-finite-deformation.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 8, 13, 14, 15
