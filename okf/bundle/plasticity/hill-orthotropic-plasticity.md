---
type: Model
title: hill orthotropic plasticity
description: Quadratic anisotropic yield function with volume-preserving plastic flow, requiring six parameters for orthotropic plasticity.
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

Quadratic anisotropic yield function with volume-preserving plastic flow, requiring six parameters for orthotropic plasticity.

# Key facts

- Hill plasticity is volume preserving, so the plastic volumetric strain rate is zero, and it is an extension of von Mises J2 plasticity.[^R0077]
- Six parameters F, G, H, L, M, N define orthotropic plasticity, compared with nine elastic coefficients for orthotropic elasticity.[^R0077]
- The shear coefficients L, M, N are positive and set by the shear yield stresses on the orthotropy planes; at most one of F, G, H can be negative.[^R0077]

# Equations

- $Q_p = F(\sigma_{22}-\sigma_{33})^2+G(\sigma_{33}-\sigma_{11})^2+H(\sigma_{11}-\sigma_{22})^2+2L\sigma_{23}^2+2M\sigma_{31}^2+2N\sigma_{12}^2-1$ — Hill quadratic yield function in orthotropy axes, F G H L M N anisotropy coefficients[^R0077]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 298, 299, 300
