---
type: Equation
title: zener hollomon parameter
description: A temperature-compensated strain rate parameter that combines strain rate and an Arrhenius temperature term to characterize hot deformation.
tags:
- zener-hollomon
- hot deformation
- strain rate
- dynamic recovery
- flow stress
- arrhenius
aliases:
- zener-hollomon parameter
sources:
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Zener-Hollomon parameter is a combined strain rate and temperature parameter used to describe hot deformation. It multiplies the strain rate by an Arrhenius temperature term, so that flow stress can be linked to forming temperature and strain rate. It is also used in hyperbolic sine constitutive relations for hot deformation.[^R0438][^R0111]

# Key facts
- A low Zener-Hollomon parameter promotes dynamic recovery and facilitates deformation.[^R0111]
- Because a low value eases deformation, creep and hot deformation require lower external stress.[^R0111]
- The parameter combines strain rate and an Arrhenius temperature term, linking flow stress to forming temperature and strain rate.[^R0438]

# Equations
- $Z=\dot{\varepsilon}\exp\left(\frac{Q}{RT}\right)$, where $Z$ is the Zener-Hollomon parameter, $\dot{\varepsilon}$ is the strain rate, $Q$ is the activation energy, $R$ is the gas constant and $T$ is the absolute temperature.[^R0111][^R0438]

# Practical guidance
- Lower Zener-Hollomon values (for example from lower strain rates or higher temperatures, since $Z$ falls as $T$ rises) favor dynamic recovery and reduce the external stress needed for creep and hot deformation.[^R0111]

# Related concepts

- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [johnson-cook model](/rate_temperature/johnson-cook-model.md)
- [strain rate hardening](/rate_temperature/strain-rate-hardening.md)

[^R0111]: Deformation Microstructure and Recovery (2020), p. 10
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 20
