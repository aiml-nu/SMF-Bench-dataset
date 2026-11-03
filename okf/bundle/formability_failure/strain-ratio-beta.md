---
type: Property
title: strain ratio beta
description: Strain ratio beta is the ratio of minor to major in-plane principal strain, used to characterise strain paths such as wrinkling onset and related to the stress ratio alpha for isotropic plane-stress loading.
tags:
- strain ratio
- stress ratio
- plane stress
- wrinkling
- pure shear
- levy-mises
sources:
- id: R0386
  resource: /references/R0386.md
  title: Determination of the Wrinkling Limit Curve in Sheet Metal
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strain ratio beta is the ratio of the in-plane minor principal strain to the major principal strain, $\beta=\varepsilon_2/\varepsilon_1$. It describes the strain path at a given state, including the onset of wrinkling. For an isotropic material in plane stress under proportional loading, it is linked to the stress ratio alpha through the Levy-Mises relation.

# Key facts

### Wrinkling and specimen behaviour
- An approximate ratio of critical strains of -1 indicates a state of pure shear in principal strain space [^R0386]
- YBT and ST onset points were near -1 under methodology A [^R0386]
- For the UCT, beta at onset starts near -1 and becomes progressively more negative as specimen length decreases [^R0386]

### Relation to stress ratio
- For an isotropic material, beta and alpha are related by $\beta=(2\alpha-1)/(2-\alpha)$ and equivalently $\alpha=(2\beta+1)/(2+\beta)$ [^R0412]
- Uniaxial tension gives beta = -1/2 [^R0412]
- Equal biaxial stretching (alpha = 1) gives beta = 1, meaning equal strain increments [^R0412]

# Equations
- $\beta=\dfrac{\varepsilon_2}{\varepsilon_1}$: strain ratio, minor in-plane strain $\varepsilon_2$ over major in-plane strain $\varepsilon_1$ at wrinkling onset [^R0386]
- $\beta=\dfrac{\varepsilon_2}{\varepsilon_1}=\dfrac{2\alpha-1}{2-\alpha}$: strain ratio from stress ratio $\alpha$ for an isotropic material in plane-stress proportional loading [^R0412][^R0386]

# Practical guidance
- Use the isotropic relation $\beta=(2\alpha-1)/(2-\alpha)$ to convert between stress and strain ratios for isotropic plane-stress proportional loading [^R0412]

# Related concepts

- [wrinkling limit curve](/formability_failure/wrinkling-limit-curve.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [stress ratio alpha](/plasticity/stress-ratio-alpha.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [volume constancy](/plasticity/volume-constancy.md)

[^R0386]: Determination of the Wrinkling Limit Curve in Sheet Metal (2023), p. 6, 7, 9
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 66, 67
