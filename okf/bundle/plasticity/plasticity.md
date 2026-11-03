---
type: Phenomenon
title: plasticity
description: Plasticity is a material's ability to deform permanently under stress without fracturing, which lets sheet metal change shape and governs stretching or shrinking during reforming.
tags:
- plasticity
- yield criteria
- hardening
- sheet metal
- bauschinger effect
- springback
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0174
  resource: /references/R0174.md
  title: 'Automotive Bodywork: How to Form, Fit and Smooth Sheetmetal'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plasticity is the ability of a material to deform permanently under stress, whereas elastic deformation is reversible and plastic deformation is irreversible. For sheet metal it is the ability to be permanently deformed without fracturing, which governs how panels stretch or shrink when reshaped. Elastoplastic modelling uses yield criteria and hardening rules, and plastic flow begins when the yield function reaches zero. [^R0077][^R0174][^R0403]

# Key facts

### Yield and flow
- Plastic flow begins when the yield function reaches zero. [^R0077]
- The default yield criterion is von Mises stress with associated plastic potential; Tresca and Hill orthotropic criteria and user-defined yield functions are also available. [^R0077]

### Hardening
- Linear isotropic hardening increases yield stress proportionally to effective plastic strain, with the tangent modulus related to Young's modulus. [^R0077]
- Ludwik, Swift, Voce and Hockett-Sherby hardening use power or exponential laws. [^R0077][^R0077]
- Linear kinematic hardening is Prager's model, so the back stress is collinear with the plastic strain tensor. [^R0077][^R0077]
- Armstrong-Frederick and Chaboche models add rate-dependent back-stress evolution. [^R0077][^R0077]

### Practical behaviour in sheet metal
- Plasticity lets sheet metal change shape without breaking, and it comes into play whenever the shape is changed. [^R0174]
- Metal deformed in tension, such as die stamping, is stretched as a normal result of plastic deformation. [^R0174]
- Metal stretched beyond its plastic limit during fabrication or in a collision must be counteracted by shrinking it. [^R0174]
- Metal forming involves much plasticity because metal products are made by permanently deforming metal. [^R0403]
- Bauschinger effect: plastic deformation in one direction raises yield strength in that direction and lowers it in the reverse direction. [^R0403]

# Equations
- Ludwik power-law hardening: $\sigma_{ys}=\sigma_{ys0}+k\,\varepsilon_{pe}^{\,n}$, where $\sigma_{ys}$ is yield stress, $\sigma_{ys0}$ initial yield stress, $k$ strength coefficient, $\varepsilon_{pe}$ effective plastic strain, $n$ hardening exponent. [^R0077]
- Swift hardening: $\sigma_{ys}=\sigma_{ys0}\left(1+\frac{\varepsilon_{pe}}{\varepsilon_0}\right)^{n}$, where $\varepsilon_0$ is a reference strain and $n$ the hardening exponent. [^R0077]
- Voce saturation hardening: $\sigma_{ys}=\sigma_{ys0}+\sigma_{sat}\left(1-e^{-\beta\varepsilon_{pe}}\right)$, where $\sigma_{sat}$ is saturation flow stress and $\beta$ the saturation exponent. [^R0077]
- Armstrong-Frederick back-stress rate: $\dot\sigma_b=\tfrac{2}{3}C_k\dot\varepsilon_p-\gamma_k\dot\varepsilon_{pe}\sigma_b$, where $\sigma_b$ is back stress, $C_k$ kinematic modulus, $\gamma_k$ kinematic parameter, $\dot\varepsilon_p$ plastic strain rate and $\dot\varepsilon_{pe}$ effective plastic strain rate. [^R0077]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [creep](/rate_temperature/creep.md)
- [stretching](/plasticity/stretching.md)
- [shrinking](/plasticity/shrinking.md)
- [elasticity](/springback_residual/elasticity.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [formability](/formability_failure/formability.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 455, 456, 457, 458
[^R0174]: Automotive Bodywork: How to Form, Fit and Smooth Sheetmetal (), p. 5
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 45, 46
