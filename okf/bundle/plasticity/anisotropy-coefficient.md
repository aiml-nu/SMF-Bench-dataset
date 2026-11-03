---
type: Property
title: anisotropy coefficient
description: Anisotropy coefficients (Lankford r-values and related yield-criterion parameters) quantify how sheet metal's plastic flow and yielding depend on loading direction relative to the rolling direction.
tags:
- anisotropy
- r-value
- lankford coefficient
- yield criterion
- sheet metal
- plastic strain ratio
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The anisotropy coefficient describes the directional dependence of plastic flow and yielding in sheet metal. The Lankford r-value is the ratio of width strain to thickness strain in a uniaxial tensile test, equivalently the ratio of transverse to through-thickness plastic strain rate under in-plane uniaxial loading. Anisotropy coefficients are parameters of anisotropic yield criteria, identified by fitting to experimental data. [^R0353][^R0407][^R0385]

# Key facts

### Definition and measurement
- The r-value is the ratio of width strain to thickness strain in a uniaxial tensile test. [^R0353]
- The anisotropy parameter R is the ratio of transverse plastic strain rate to through-thickness plastic strain rate under in-plane uniaxial loading. [^R0407]
- r-values are measured by cutting specimens at a given angle from the rolling direction and straining them longitudinally; the recommended strain for measurement is 20% of the specimen length. [^R0033]
- Anisotropy coefficients are normally measured at 0, 45 and 90 degrees to the rolling direction, which are the minimum planar directions needed for identification. [^R0353][^R0033]
- The normalized uniaxial yield stress and anisotropy coefficient are defined along a direction inclined by an angle from the rolling direction; a separate bi-axial anisotropy coefficient describes bi-axial traction. [^R0385]

### Identification in yield criteria
- Anisotropy coefficients of a yield criterion can be found by minimizing an error function comparing calculated and experimental yield stresses and r-values. [^R0385]
- Anisotropy coefficients at 0, 45 and 90 degrees are the minimum inputs for a flexible yield criterion, with at least seven parameters recommended. [^R0033]

### CPB06ex2 example (AA5042)
- For the CPB06ex2 yield criterion, the anisotropy coefficients C12, C13, C22, C23, C33 and C66 are tabulated as functions of plastic work per unit volume. [^R0385]
- At initial yielding, the CPB06ex2 coefficients for AA5042 are approximately C12 = -0.0272, C13 = -0.6011, C22 = 1.2870, C23 = 0.6884, C33 = -0.2736 and C66 = 1.1514. [^R0385]
- For plane stress analysis, the coefficients C44, C44', C55 and C55' are set to zero. [^R0385]

### Effects on forming limits and localisation
- Larger averaged R lowers the major strain on the strain based FLC but raises the major stress achievable on the stress based FLC. [^R0296]
- Anisotropy dependence of the strain based FLD has not been observed experimentally and degenerates with a higher order Hill criterion. [^R0296]
- Anisotropy and the R parameter affect plastic localisation. [^R0407]

# Equations
- $R = \frac{r_0 + 2 r_{45} + r_{90}}{4}$, where $R$ is the averaged anisotropy coefficient and $r_0$, $r_{45}$, $r_{90}$ are the r-values at 0, 45 and 90 degrees to the rolling direction. [^R0296]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [earing](/quality_defects/earing.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [r-value](/plasticity/r-value.md)
- [error function minimization](/process_design_simulation/error-function-minimization.md)
- [plastic work](/hardening_microstructure/plastic-work.md)
- [yield function](/plasticity/yield-function.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 4
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 22, 23
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 4, 5
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 3, 4, 6
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 275, 285
