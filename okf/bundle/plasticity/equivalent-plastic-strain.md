---
type: Property
title: equivalent plastic strain
description: Scalar measure of accumulated plastic deformation, paired with equivalent stress, that drives hardening evolution and quantifies localization such as necking.
tags:
- plasticity
- hardening
- strain measure
- necking
- internal variable
sources:
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Equivalent plastic strain is a scalar measure of accumulated plastic deformation, paired with equivalent stress. It is zero at the yield point and forms the strain axis of the equivalent-plastic stress-strain curve. It serves as the internal variable that drives hardening evolution and is used to quantify localization. [^R0072][^R0277]

# Key facts

### Definition and reference state
- It is computed from the six plastic strain components rather than from total strain, and equals zero at yield. [^R0072]
- In an ideal uniaxial tensile specimen it equals the first principal plastic strain. [^R0072]

### Role in hardening
- Hardening terms in the model are expressed as functions of the equivalent plastic strain, which is the variable that drives their evolution. [^R0277]

### Role in necking and localization
- Large plastic strains concentrate at the vertical symmetry plane of the necked bar and drive necking. [^R0343]
- The maximum equivalent plastic strain is evaluated on the specimen at the last displacement step to quantify the severity of necking. [^R0343]

# Equations
- $\bar{\varepsilon}=\sqrt{\tfrac{2}{3}\varepsilon_{ij}'\varepsilon_{ij}'}=\sqrt{\tfrac{2}{3}(\varepsilon_1^2+\varepsilon_2^2+\varepsilon_3^2)}$, where $\bar{\varepsilon}$ is the equivalent plastic strain, $\varepsilon_{ij}'$ are the deviatoric plastic strain components, and $\varepsilon_1,\varepsilon_2,\varepsilon_3$ are the principal plastic strains. [^R0072]

# Practical guidance
- Evaluate the maximum equivalent plastic strain on the specimen at the last displacement step when quantifying necking severity. [^R0343]

# Related concepts

- [equivalent stress](/plasticity/equivalent-stress.md)
- [equivalent-plastic stress strain curve](/hardening_microstructure/equivalent-plastic-stress-strain-curve.md)
- [armstrong-frederick kinematic hardening](/hardening_microstructure/armstrong-frederick-kinematic-hardening.md)
- [self-compensation of isotropic hardening](/hardening_microstructure/self-compensation-of-isotropic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [necking](/formability_failure/necking.md)
- [strain localization](/formability_failure/strain-localization.md)

[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 1, 2
[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 5
[^R0343]: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library) (2023), p. 5, 6, 16
