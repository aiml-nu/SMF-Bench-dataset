---
type: Model
title: incremental plasticity
description: Incremental plasticity is a framework that splits total strain increments into elastic and plastic parts and tracks irreversible deformation along the loading history.
tags:
- plasticity
- incremental plasticity
- strain increment
- deformation theory
- von Mises
- prandtl-reuss
sources:
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Incremental plasticity is a plasticity theory, associated with von Mises and Prandtl-Reuss, that describes irreversible deformation as dependent on loading history. It splits each total strain increment into elastic and plastic parts, and is used to predict strains from stresses, for example in torsion. It contrasts with deformation theory, which assumes a strain energy potential.

# Key facts

### Comparison with deformation theory
- Deformation theory assumes a strain energy potential and does not describe irreversible plastic deformation, so it excludes local unloading and changes of loading direction in stress space.[^R0280]
- Incremental plasticity is physically more realistic for real material behaviour, though it is less convenient for J-integral path independence.[^R0280]
- Differences between incremental and deformation plasticity are smallest under proportional monotonic traction loading, so results are then best.[^R0280]

### Strain decomposition and elasticity
- The total strain increment equals the sum of elastic and plastic increments, with elastic increments from Hooke's law assuming nominally isotropic elasticity.[^R0040]

### Prediction procedure
- Predicted shear strains follow a flow chart: elastic-only response until the effective stress reaches the reference yield stress, then combined elastic and plastic increments.[^R0040]

# Equations
- Total strain increment: $d\varepsilon_{ij} = d\varepsilon^e_{ij} + d\varepsilon^p_{ij}$, where $d\varepsilon^e_{ij}$ is the elastic and $d\varepsilon^p_{ij}$ the plastic strain increment.[^R0040]
- Elastic strain increment (Hooke's law): $d\varepsilon^e_{ij} = \frac{1}{E}\left[(1+\nu)d\sigma_{ij} - \nu\, d\sigma_{kk}\delta_{ij}\right]$, where $E$ is the elastic modulus, $\nu$ the Poisson ratio, $\delta_{ij}$ the Kronecker delta and $d\sigma_{ij}$ the stress increment.[^R0040]

# Related concepts

- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [J-integral](/formability_failure/j-integral.md)
- [path-dependence of the J-integral](/formability_failure/path-dependence-of-the-j-integral.md)
- [deformation theory of plasticity](/plasticity/deformation-theory-of-plasticity.md)

[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 4, 9
[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 11, 12, 17, 18
