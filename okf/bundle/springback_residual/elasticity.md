---
type: Property
title: elasticity
description: 'Elasticity in sheet metal forming: the reversible ability of metal to deform under load and return to its original shape when the load is released.'
tags:
- elasticity
- young's modulus
- springback
- elastic strain
- strain path change
- yield surface
sources:
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
- id: R0174
  resource: /references/R0174.md
  title: 'Automotive Bodywork: How to Form, Fit and Smooth Sheetmetal'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Elasticity is the ability of a metal to bend up to a point and return to its original shape when the load is released; this behaviour is often called memory [^R0174][^R0096]. In sheet metal forming, elastic strains are recovered when the forces bending or holding the metal are released, so the metal returns toward its last stable configuration [^R0174]. Elastic strain contributions matter most after an abrupt strain-path change, where they interact with subsequent plastic strains [^R0096].

# Key facts

### Elastic recovery
- Elastic bending is recovered when the forces bending or holding the metal are released, so the metal returns toward its last stable configuration [^R0174].

### Strain-path change
- Elastic strains are comparable in magnitude to the small plastic strains in the second path, so the elastic-plastic interaction strongly affects the result [^R0096].
- A lower Young's modulus leads to a larger outward deviation of the apparent yield surface after an abrupt strain-path change [^R0096].
- The immediate post-vertex shape of the apparent yield surface is not affected by the Young's modulus [^R0096].

# Equations
- $\dot{\varepsilon}=\dot{\varepsilon}^{e}+\dot{\varepsilon}^{vp}$: total strain rate $\dot{\varepsilon}$ is the sum of elastic $\dot{\varepsilon}^{e}$ and visco-plastic $\dot{\varepsilon}^{vp}$ parts [^R0096].
- $\dot{\sigma}=\mathbf{C}:\dot{\varepsilon}^{e}$: stress rate $\dot{\sigma}$ equals the fourth-order elasticity tensor $\mathbf{C}$ (built from Young's modulus $E$ and Poisson ratio $\nu$) contracted with the elastic strain rate [^R0096].

# Related concepts

- [abrupt strain-path change method](/testing_characterisation/abrupt-strain-path-change-method.md)
- [apparent non-normality](/plasticity/apparent-non-normality.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [plasticity](/plasticity/plasticity.md)
- [springback](/springback_residual/springback.md)

[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 5, 16, 17
[^R0174]: Automotive Bodywork: How to Form, Fit and Smooth Sheetmetal (), p. 5
