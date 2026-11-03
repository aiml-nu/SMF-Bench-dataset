---
type: Model
title: convexity of yield surface
description: Convexity of the yield surface is a requirement ensuring unique numerical solutions and consistency with Drucker's stability postulate and maximum plastic dissipation/resistance principles.
tags:
- yield surface
- convexity
- drucker postulate
- maximum plastic dissipation
- hardening
- plasticity
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A yield surface must be convex so that the plasticity problem has unique numerical solutions. Convexity is tied to Drucker's stable plastic material and to the principle of maximum plastic resistance, which requires the elastic region to lie on one side of the tangent plane at each yield surface point. During hardening, the yield function is required to remain convex, and this requirement is used to derive physical bounds on distortional hardening parameters.

# Key facts

### Requirement and justification
- A yield surface must be convex for unique numerical solutions of the plasticity analysis to be guaranteed, a requirement tied to Drucker's stable plastic material [^R0043]
- Convexity follows from Drucker's stability postulate and the principle of maximum plastic resistance [^R0043]
- If the yield surface were not convex, some admissible stresses would lie outside the tangent and the maximum plastic dissipation inequality would be violated [^R0051]

### Geometric criterion
- A yield surface is convex if its curvature is non-negative everywhere, i.e. the curvature tensor (Hessian of the yield function in the tangent plane) is positive semi-definite [^R0043]
- Convexity holds only when the yield surface is convex and the plastic strain rate vector is normal to it, satisfying the principle of maximum plastic resistance [^R0043]

### Conditions for hardening models
- For the model without curvature difference (bC=0), convexity holds if bD < 1 and bL < 1 [^R0108]
- A sufficient condition for convexity of the fully coupled model is 1 - bD - bC ckin/bkin > 0 with bC >= 0 and ckin/bkin >= 0 [^R0108]

# Equations
- Principle of maximum plastic resistance: $\left(\sigma_{ij}-\sigma_{ij}^{*}\right)\cdot\left(d\varepsilon^{p}_{ij}\right)\geq 0$, where $\sigma_{ij}$ is the stress, $\sigma_{ij}^{*}$ is a stress that just satisfies the yield criterion, and $d\varepsilon^{p}_{ij}$ is the plastic strain rate; the angle between the stress difference and plastic strain rate is at most 90 degrees [^R0043]
- Simple necessary condition for convexity: $1 - b_D - b_C \frac{c_{kin}}{b_{kin}} \alpha > 0$, where $\alpha = N : N_\phi$, $b_D$ and $b_C$ are weighting parameters, and $c_{kin}/b_{kin}$ is the ratio of Armstrong-Frederick parameters [^R0108]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [GYS yield function](/plasticity/gys-yield-function.md)
- [principle of maximum plastic dissipation](/plasticity/principle-of-maximum-plastic-dissipation.md)
- [distortional hardening](/hardening_microstructure/distortional-hardening.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 65, 66
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 40
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 16, 17, 18
