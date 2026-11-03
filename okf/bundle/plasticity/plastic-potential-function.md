---
type: Model
title: plastic potential function
description: A scalar function whose gradient gives the direction of the plastic strain increment; under non-associated flow it can differ from the yield function and is calibrated from strain ratios.
tags:
- plasticity
- flow rule
- plastic potential
- non-associated flow
- anisotropy
- hill model
sources:
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plastic potential function is a scalar function whose gradient gives the direction of the plastic strain increment. Under non-associated flow it can differ from the yield function and governs deformation anisotropy. In non-associated models it is calibrated from strain ratios rather than from directional yield stresses.

# Key facts
- Summaries describe the function as governing deformation anisotropy when it differs from the yield function under non-associated flow [^R0324][^R0048].
- In the non-associated model the Hill plastic potential is calibrated from Lankford ratios r0, r45 and r90 instead of directional yield stresses [^R0324].
- The plastic strain increment is the product of the plastic compliance factor and the gradient of the plastic potential [^R0324].
- In circular cup drawing the choice of plastic potential function affected predicted cup height more than the yield function under the non-associated flow rule [^R0048].

# Equations
- Hill-type plastic potential: $f_p = \sigma_{iso} = \left(\sigma_{11}^2 + \lambda_p \sigma_{22}^2 - 2\nu_p \sigma_{11}\sigma_{22} + \rho_p \sigma_{12}^2\right)^{1/2}$, where $f_p$ is the plastic potential, $\sigma_{ij}$ are stress components, and $\lambda_p$, $\nu_p$, $\rho_p$ are plastic potential parameters calibrated from Lankford ratios [^R0324].
- Plastic strain increment: $d\varepsilon^p = d\lambda\, n$, $n = \partial f_p/\partial \sigma$, where $d\varepsilon^p$ is the plastic strain increment, $d\lambda$ is the plastic multiplier (compliance factor), and $n$ is the flow direction from the plastic potential gradient [^R0324].

# Related concepts

- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [r-value](/plasticity/r-value.md)
- [yield function](/plasticity/yield-function.md)
- [plastic compliance factor](/plasticity/plastic-compliance-factor.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)

[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 9, 10
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 3
