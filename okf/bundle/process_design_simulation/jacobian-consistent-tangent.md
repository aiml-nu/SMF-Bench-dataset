---
type: Operation
title: jacobian consistent tangent
description: Material tangent (6x6) used by the finite element solver, computed by component-wise perturbation of the relative deformation gradient and re-solving the stress update; falls back to the previous tangent if it does not converge.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Material tangent (6x6) used by the finite element solver, computed by component-wise perturbation of the relative deformation gradient and re-solving the stress update; falls back to the previous tangent if it does not converge.

# Key facts

- Each of six components of the relative deformation gradient is perturbed by a small amount deps, the stress update is repeated, and the jacobian column is the difference of Cauchy stress vectors divided by deps; the result is symmetrised.[^R0003]
- The jacobian is recomputed only every njaco increments; if the perturbed stress update does not converge, the jacobian of the previous converged increment is reused.[^R0003]
- Shear-component perturbations are applied as deps/2 in some versions because of the symmetric vector-to-tensor conversion, so only one off-diagonal component is counted.[^R0003]

# Equations

- $J_{:,i}=\frac{\sigma^{per}_{vec}-\sigma_{vec}}{\varepsilon}$ — Column i of the material tangent from perturbed Cauchy stress vector minus reference stress vector, divided by perturbation size deps.[^R0003]

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 167, 168, 169, 184, 189, 190
