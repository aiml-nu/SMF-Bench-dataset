---
type: Model
title: elastoplasticity finite deformation
description: Large-strain elastoplastic constitutive modelling using multiplicative decomposition of the deformation gradient into elastic and plastic parts with a hyperelastic elastic response.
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

Large-strain elastoplastic constitutive modelling using multiplicative decomposition of the deformation gradient into elastic and plastic parts with a hyperelastic elastic response.

# Key facts

- The deformation gradient is decomposed as F = Fe Fp into elastic and plastic parts with a stress-free intermediate configuration, a formulation preferred for large-deformation isotropic metals.[^R0153]
- The return mapping is performed in principal stress space using logarithmic principal strains, preserving the classical infinitesimal return mapping algorithm.[^R0153]
- The material in the example used Young's modulus 206.9 GPa, Poisson's ratio 0.29, plastic hardening modulus 1.1 GPa and initial yield stress 0.5 GPa with linear isotropic hardening.[^R0153]

# Equations

- $F = F^e F^p$ — Multiplicative decomposition of deformation gradient into elastic part F^e and plastic part F^p.[^R0153]
- $\epsilon^e_i = \log(\lambda_i)$ — Principal logarithmic elastic strain, where lambda_i is the square root of the i-th principal value of the left Cauchy-Green tensor b^e.[^R0153]

# Related concepts

- [spring-back](/springback_residual/spring-back.md)
- [tangent stiffness matrix](/process_design_simulation/tangent-stiffness-matrix.md)
- [reproducing kernel particle method](/process_design_simulation/reproducing-kernel-particle-method.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 2, 5, 16
