---
type: Model
title: J2 plasticity
description: Rate-independent isotropic von Mises (J2) plasticity with isotropic hardening, widely used for macroscopic modelling of DP steel but unable to resolve grain-scale heterogeneity.
tags:
- j2 plasticity
- isotropic hardening
- von mises
- dual phase steel
- flow curve
- constitutive model
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rate-independent J2 plasticity with isotropic hardening is an isotropic von Mises plasticity framework. It is commonly used to model the phases of dual-phase (DP) steel with fitted flow curves. It is efficient and adequate for the macroscopic response but cannot resolve grain-scale heterogeneity.[^R0017]

# Key facts

### Modelling setup
- Applied to both ferrite and martensite with Young's modulus 210 GPa and Poisson's ratio 0.3.[^R0017]
- Described as the most commonly used phenomenological framework for DP steels.[^R0017]

### Performance
- Gave a good overall fit to experimental flow curves up to necking for DP1 to DP4 without parameter identification on the RVE.[^R0017]
- Numerically more efficient than alternatives and preferred when grain-scale effects are out of scope.[^R0017]
- Cannot resolve grain-scale heterogeneity.[^R0017]

### Hardening law
- Swift hardening fits uniform elongation well but must be modified at higher strains.[^R0017]

# Equations
- Swift hardening law: $s = A(\varepsilon_0 + \varepsilon^P)^n$, where $s$ is the deformation resistance, $A$ is a constant, $\varepsilon_0$ is the pre-strain, $\varepsilon^P$ is the plastic strain and $n$ is the exponent.[^R0017]

# Practical guidance
- Prefer J2 plasticity with isotropic hardening when grain-scale effects are out of scope, because it is numerically more efficient.[^R0017]
- Modify the Swift hardening law at higher strains, since the unmodified form fits only uniform elongation well.[^R0017]

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [ferrite](/hardening_microstructure/ferrite.md)
- [martensite](/hardening_microstructure/martensite.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 13, 14, 42, 45, 57, 74
