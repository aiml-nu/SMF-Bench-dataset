---
type: Property
title: strain ratio
description: Strain ratio beta (minor-to-major principal strain ratio) defines the in-plane strain path and deformation mode of a sheet element, with key reference values from uniaxial tension to equibiaxial stretching.
tags:
- strain ratio
- strain path
- anisotropy
- forming limit
- sheet metal
- deformation mode
sources:
- id: R0030
  resource: /references/R0030.md
  title: Comments on Anisotropic Yield Criteria
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0330
  resource: /references/R0330.md
  title: Localized necking in thin sheets
- id: R0379
  resource: /references/R0379.md
  title: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strain ratio is the ratio of minor to major principal (true or logarithmic) strain, commonly written beta = epsilon2/epsilon1, and is often denoted alpha or rho in different sources. For a proportional (linear) strain path it is constant and it characterises the in-plane deformation mode of a sheet element. It is also used to define the plastic strain ratio (R value) in anisotropy parameters of yield criteria.[^R0412][^R0560][^R0456]

# Key facts

### Reference values
- Uniaxial tension of an isotropic material gives beta = -1/2.[^R0412][^R0403][^R0576]
- Plane strain gives beta = 0.[^R0412][^R0560][^R0576]
- Equibiaxial (balanced biaxial) stretching gives beta = 1.[^R0412][^R0576]
- Pure shear or drawing (constant thickness) gives beta = -1.[^R0412][^R0560]
- Uniaxial compression gives beta = -2.[^R0412][^R0560]
- For sheet forming with the major direction chosen as the greatest principal stress, beta lies between -2 and 1.[^R0560]

### Thinning and thickening
- Beta between -1 and 1 gives thinning, beta exactly -1 gives no thickness change, and beta between -2 and -1 gives thickening.[^R0412]
- Paths with beta > -1 thin the sheet and paths with beta < -1 thicken it.[^R0560]
- Thinning occurs only when beta > -1; for beta below -1 thinning does not occur and the maximum tension situation is not reached.[^R0412]

### Stress ratio relation
- Stress ratio alpha = sigma2/sigma1 and strain ratio beta together define the proportional strain path.[^R0412]
- For isotropic Mises material under plane stress with proportional straining, the stress ratio is sigma2/sigma1 = (1+2 rho)/(2+rho), with biaxial stretching at rho > 0, uniaxial tension at rho = -0.5, and plane strain at rho = 0.[^R0330]
- Under the associated flow rule, the stress ratio relates to strain ratio as alpha = (2 beta+1)/(2+beta).[^R0576]

### Measurement and wrinkling
- Beta is calculated from measured grid strains, and a constant beta defines a linear strain path.[^R0412]
- In one experimental study the measured strain ratio was -0.85 for the uniaxial path (deviation from ideal -0.5 attributed to cruciform geometry) and 0.78 for the biaxial path.[^R0282]
- Hosford and Caddell showed that wrinkling is expected when the absolute value of the principal strain ratio exceeds a critical value, and the greater its absolute value the greater the wrinkling likelihood.[^R0379]

### Anisotropy
- Hill's 1948 criterion constants can be expressed in terms of strain ratios measured in the rolling, transverse and 45 degree directions.[^R0030]
- Hill's 1948 relation links the R value at angle theta to strain ratios measured at 0, 45 and 90 degrees.[^R0030]

# Equations
- $\beta=\varepsilon_2/\varepsilon_1=\varepsilon_{min}/\varepsilon_{max}$, where $\varepsilon_2$ (or $\varepsilon_{min}$) is the minor principal strain and $\varepsilon_1$ (or $\varepsilon_{max}$) is the major principal strain.[^R0412][^R0379][^R0456]
- $\beta=\varepsilon_y/\varepsilon_x$, where $\varepsilon_y$ is the minor (transverse) strain and $\varepsilon_x$ the major strain.[^R0456][^R0282]
- $\beta=d\varepsilon_2/d\varepsilon_1$, the ratio of strain increments for a path defined by increments.[^R0403]
- $\beta=\ln(d_2/d_0)/\ln(d_1/d_0)$, where $d_0$ is the initial circle diameter and $d_1$, $d_2$ are the major and minor deformed diameters.[^R0560]
- $\alpha=\sigma_2/\sigma_1=\dfrac{2\beta+1}{2+\beta}$, where $\alpha$ is the stress ratio and $\beta$ the strain ratio (associated flow rule).[^R0576]
- $\alpha=\sigma_2/\sigma_1=\dfrac{1+2\rho}{2+\rho}$, where $\rho$ is the strain ratio for an isotropic Mises sheet in plane stress.[^R0330]

# Related concepts

- [stress ratio](/plasticity/stress-ratio.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [effective strain](/plasticity/effective-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [strain path](/formability_failure/strain-path.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [continuous strain path change](/plasticity/continuous-strain-path-change.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [localized necking](/formability_failure/localized-necking.md)
- [draw-wall wrinkling](/quality_defects/draw-wall-wrinkling.md)

[^R0030]: Comments on Anisotropic Yield Criteria (1985), p. 1, 3, 4
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 4, 8
[^R0330]: Localized necking in thin sheets (1975), p. 11, 12
[^R0379]: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design (2002), p. 3
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 179
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 43, 44, 87, 88, 89, 90, 91, 92, 98, 100, 105, 130, 131, 135, 136
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 316
[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 4, 5, 7
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 8
