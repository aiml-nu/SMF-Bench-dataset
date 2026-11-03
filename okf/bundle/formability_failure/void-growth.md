---
type: Phenomenon
title: void growth
description: Enlargement of voids during plastic straining, promoted by high stress triaxiality, which softens the material and leads to ductile fracture and limited formability in sheet metal.
tags:
- void growth
- ductile fracture
- stress triaxiality
- porosity
- formability
- damage mechanics
sources:
- id: R0039
  resource: /references/R0039.md
  title: Approximate yield criteria for anisotropic metals with prolate or oblate voids
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Void growth is the enlargement of microvoids in a plastically deforming metal, driven by matrix plastic flow. It is strongly dependent on stress triaxiality and effective strain. As voids enlarge, the macroscopic material softens, which leads to ductile fracture and limits formability of ductile sheet metal.[^R0050][^R0407]

# Key facts

### Dependence on stress state
- Growth rate depends exponentially on stress triaxiality, defined as mean stress divided by von Mises equivalent stress.[^R0407]
- At high positive triaxiality, void growth rate is exponential in the mean-to-equivalent stress ratio.[^R0050]
- Low triaxiality leads to void elongation with negligible net porosity growth, as seen in Glidcop.[^R0050]
- Uniaxial tension (triaxiality 1/3) gives almost no porosity evolution after a short transient, so the macroscopic response matches the matrix.[^R0050]

### Growth constant
- In the original Rice-Tracey model, alpha is 0.283 for axisymmetric tension.[^R0050]
- Huang's more accurate dilatation computation gives alpha = 0.427, about a 50 percent increase over the original.[^R0050]
- These two alpha values are from different computations and are both reported in the notes.[^R0050]

### Kinetics and morphology
- Voids elongate at about twice the rate of the specimen initially because they concentrate stress, and later extend more slowly.[^R0050]
- Growth kinetics are slowed for small particles, when void size is less than about 400 Burgers vectors.[^R0050]
- Gurson's model assumes spherical voids that keep their shape; real voids are non-spherical, flattened in the thickness direction and elongated in the rolling direction in as-received sheet.[^R0407]
- Void growth in a metal matrix obeying Hill's criterion had been studied only for spherical and cylindrical voids before this work.[^R0039]

### Strain rate
- Increasing strain rate in tests has a weak effect on void growth rate, while plastic flow localization in necks raises the local strain rate during the test.[^R0050]

### Porosity levels and damage
- At the onset of a macroscopic crack in notched specimens, local porosity is about 0.01, while structural metals start from porosity around 1e-4, and void enlargement ratios above 4-5 can be reached.[^R0050]
- Void growth, nucleation and coalescence reduce the formability of ductile sheet; the effect of void growth on the forming limit curve was studied with Gurson's model in membrane finite element analysis.[^R0407]

# Equations
- Rice-Tracey void growth rate for spherical voids: $\frac{\dot R}{R} = \alpha(\nu)\exp\left(\frac{3}{2}\frac{\sigma_m}{\bar\sigma}\right)\dot\varepsilon_{eq}$[^R0050], where $R$ is void radius, $\sigma_m$ is mean stress, $\bar\sigma$ is flow stress, $\dot\varepsilon_{eq}$ is equivalent strain rate, and $\alpha(\nu)$ is a growth constant depending on the Lode variable $\nu$.
- Gurson damage growth rate: $\frac{\dot f}{f(1-f)} = \frac{3}{2}q\frac{\bar\sigma}{\sigma_{eq}}\sinh\left(\frac{3}{2}\frac{\sigma_m}{\bar\sigma}\right)\dot\varepsilon_{eq}$[^R0050], where $f$ is void volume fraction, $\sigma_{eq}$ is equivalent stress, and $q$ is a correction factor ($q=1$ originally).

# Practical guidance
- Growth is strongly promoted by high stress triaxiality, so conditions producing high triaxiality accelerate void enlargement and softening.[^R0050][^R0407]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [gurson model](/formability_failure/gurson-model.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [gurson-tvergaard-needleman damage model](/formability_failure/gurson-tvergaard-needleman-damage-model.md)
- [hydrostatic pressure effect on formability](/formability_failure/hydrostatic-pressure-effect-on-formability.md)

[^R0039]: Approximate yield criteria for anisotropic metals with prolate or oblate voids (2006), p. 3
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 32, 33, 40, 50, 68, 114
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 136, 137, 159, 264, 265
