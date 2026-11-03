---
type: Model
title: associated flow rule
description: The associated flow rule states that the plastic strain increment or rate is normal to the yield surface, with the yield function serving as the plastic potential.
tags:
- plasticity
- flow rule
- normality
- yield surface
- plastic potential
aliases:
- normality flow rule
- normality rule
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0117
  resource: /references/R0117.md
  title: Plane strain slip line theory for anisotropic rigid/plastic materials
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The associated flow rule is a relation stating that the plastic strain rate is proportional to the gradient of the yield function, so it is normal to the yield surface and the yield function acts as the plastic potential [^R0096][^R0043][^R0051]. Materials obeying this rule are called standard materials, and a flow rule derived from a different plastic potential is called non-associated [^R0051]. The rule is one form of the normality condition [^R0322][^R0104].

# Key facts

### Definition and normality
- The plastic strain rate direction equals the gradient of the yield function, so it is normal to the yield surface at all times [^R0096].
- The plastic potential equals the yield function, so the plastic strain increment is the partial derivative of the yield function with respect to stress [^R0047][^R0043].
- For stable (Drucker-compliant) materials the plastic strain-rate vector points along the outward normal to the yield surface, the normality rule [^R0051][^R0032].
- The normality condition states the plastic rate of deformation is the outward normal to the yield surface f = 0 [^R0322].
- Under the associated flow rule, zero dilatancy implies a pressure-insensitive yield function [^R0324].
- The plastic strain increment is normal to the yield surface and to the tangent of the yield surface at the load point [^R0412][^R0043].
- In the strain gradient framework the plastic strain rate obeys the normality rule with respect to the dissipative yield surface [^R0104].

### Stability and consistency
- The angle between dsigma and deps must not exceed 90 degrees for stable plastic work; the yield locus must be convex at every point [^R0412].
- For stable plastic response, both incremental work terms must be positive, meaning hardening (d sigma > 0) occurs [^R0412].
- For materials obeying Ilyushin's postulate, the plastic strain increment is normal to a locally smooth yield surface, with the cone of limiting normals used at a vertex [^R0104].
- The limit analysis theorems and the principle of maximum plastic dissipation are valid only for standard materials with associated flow [^R0051].
- The plastic multiplier is zero for elastic deformation and greater than zero for elasto-plastic deformation [^R0032].
- Combining plastic work with the normality rule gives the plastic multiplier equal to the effective plastic strain rate [^R0322].
- Inversion of the normality relation to express stress in terms of plastic strain rate is possible only for quadratic yield conditions [^R0322].

### Use and experimental status
- Associated flow is a common assumption for metals, and the GYS model adopts it because it has been experimentally validated for metals [^R0043].
- Combining phenomenological yield loci with the normality flow theory provides an efficient way to capture material anisotropy in deformation simulations [^R0407][^R0412].
- When the exact yield function is used with Hill'48, the common associated flow rule is obtained; associated Hill'48 flow often gives rough prediction of strain ratios because parameters are calibrated from direction-dependent yield stresses [^R0324].
- Relatively small variations in yield locus shape can significantly change cumulative strains under the normality rule [^R0286].
- Associative flow rules largely overestimate inelastic volume changes in geomaterials such as rocks and soils, and fail for high-strength steels with strength-differential effect [^R0104].
- Non-normality can appear in an associated model after strain-path change due to kinematic hardening, rate sensitivity and elasticity, even when normality is built in [^R0096].
- Normality is evaluated experimentally by comparing plastic strain directions with the yield surface computed from measured load and geometry in tube tests [^R0297].
- For a hardening material the yield surface expands isotropically in the dissipative stress space as flow stress increases with effective plastic strain [^R0104].

# Equations
- $d\varepsilon^p_{ij}=d\lambda\,\frac{\partial f}{\partial \sigma_{ij}}$, where $d\varepsilon^p_{ij}$ is the plastic strain increment, $d\lambda$ the plastic multiplier (positive scalar), $f$ the yield function and $\sigma_{ij}$ the stress component [^R0043][^R0412].
- $\dot{\varepsilon}^p_{ij}=\lambda \frac{\partial f}{\partial \sigma_{ij}},\ \lambda\ge 0,\ f\le 0,\ \lambda f=0$, where $\lambda$ is the plastic multiplier and the last conditions are the Karush-Kuhn-Tucker conditions [^R0051].
- $\dot{\varepsilon}^{vp}=\dot{\bar{\varepsilon}}^{vp}\,\mathbf{N}$, with $\mathbf{N}=\frac{\partial f}{\partial\boldsymbol{\sigma}}/\left\|\frac{\partial f}{\partial\boldsymbol{\sigma}}\right\|$, where $\mathbf{N}$ is the unit normal to the yield function $f$ [^R0096].
- $d^p = \dot\lambda\,\partial f/\partial\sigma$, where $d^p$ is the plastic rate of deformation, $\dot\lambda$ the scalar multiplier and $\sigma$ the stress [^R0322].
- $f = \bar\sigma - H(\bar\varepsilon^p)=0$, where $\bar\sigma$ is effective stress, $H$ the hardening function and $\bar\varepsilon^p$ effective plastic strain [^R0322].
- $\tan\psi=\frac{d\tau}{\tau\,d\theta}$, where $\psi$ is the angle of the outward normal to the yield locus, $\tau$ the radial stress and $\theta$ the polar angle [^R0286].

# Practical guidance
- Use the normality rule with phenomenological yield loci to capture material anisotropy in deformation simulations [^R0407].
- Check whether the normality rule holds on the subsequent yield surface before concluding that apparent non-normality is a material effect, since non-normality can arise from kinematic hardening, rate sensitivity and elasticity [^R0096].
- Do not rely on associated flow for geomaterials, where inelastic volume change is overestimated, or for high-strength steels with strength-differential effect [^R0104].

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [plastic multiplier](/plasticity/plastic-multiplier.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [yield function](/plasticity/yield-function.md)
- [drucker's postulate](/plasticity/drucker-s-postulate.md)
- [principle of maximum plastic dissipation](/plasticity/principle-of-maximum-plastic-dissipation.md)
- [apparent non-normality](/plasticity/apparent-non-normality.md)
- [von mises equivalent stress](/plasticity/von-mises-equivalent-stress.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 4, 5
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 35, 44, 46
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 5
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 33, 34, 38
[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 1, 5, 6, 10, 20
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 5, 9, 11, 22
[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 4, 8
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 5, 10
[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 22, 23, 24
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 1, 2
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 96
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 61, 62, 63, 64, 279
