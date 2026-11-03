---
type: Model
title: stress invariants
description: Scalar combinations of the stress state (deviatoric J2, J3 and volumetric/mean stress) used to build pressure-insensitive yield functions and describe stress at failure.
tags:
- stress invariants
- yield function
- deviatoric stress
- hydrostatic pressure
- j2
- j3
sources:
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stress invariants are scalar combinations of the stress tensor used to describe the state of stress independently of the coordinate frame. The deviatoric invariants J2 and J3 are built from the stress deviator and are used to construct isotropic and anisotropic yield functions. Volumetric (mean) stress captures the hydrostatic part, while the deviatoric stress captures the shape part of the state of stress at failure.

# Key facts
- For isotropic materials the yield function must be invariant under orthogonal transformations, so it can be built from J2 and J3 [^R0047].
- The KV'12 yield function does not depend on the magnitude of hydrostatic pressure, making it a pressure-insensitive model [^R0047].
- Stress invariants at failure are computed from the principal stresses; the volumetric stress is the hydrostatic part and the deviatoric stress is the shape part [^R0113].

# Equations
- $J_2=\tfrac{1}{2}\,s_{ij}s_{ij}$ and $J_3=\det(s)$, with $s_{i}=\sigma_i-\sigma_m$ and $\sigma_m=\frac{\sigma_1+\sigma_2+\sigma_3}{3}$: second and third deviatoric stress invariants, where $s$ is the stress deviator, $\sigma_i$ the principal stresses, and $\sigma_m$ the mean (hydrostatic) stress [^R0047].
- $\sigma_v=\frac{\sigma_{11}+\sigma_{22}+\sigma_{33}}{3}$: volumetric stress, the mean of the normal stress components [^R0113].

# Related concepts

- [anisotropic yield function](/plasticity/anisotropic-yield-function.md)
- [yield function](/plasticity/yield-function.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [pressure-modified von Mises criterion](/formability_failure/pressure-modified-von-mises-criterion.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 2, 4
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 99
