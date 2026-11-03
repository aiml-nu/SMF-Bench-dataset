---
type: Property
title: plastic work
description: Plastic work is the energy per unit volume expended in plastic deformation, computed from stress and plastic strain increments, and used as a hardening/evolution variable.
tags:
- plasticity
- plastic work
- hardening
- energy
- dislocations
- anisotropy
sources:
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic work is the energy expended per unit volume during plastic deformation, obtained by integrating stress against plastic strain increments. It is used as a hardening and evolution variable that does not depend on how the yield function or plastic potential is defined. Part of this energy is stored locked in dislocations and the remainder is dissipated as heat.[^R0046][^R0104][^R0576]

# Key facts

### Definition and computation
- Plastic work increment is computed directly from stress and plastic strain increments, regardless of the yield function or plastic potential definition, whereas equivalent plastic strain increments depend on those definitions.[^R0046]
- Accumulated plastic work can be used instead of equivalent plastic strain so that measured data from different tests can be compared on a common basis without converting to equivalent quantities.[^R0046]
- Plastic work per unit volume is found by integrating the flow stress over effective strain.[^R0576]

### Energy storage and dissipation
- The locked-in stored energy around dislocations is estimated at about 10% of the plastic work increment at the beginning of plastic deformation, decreasing to zero as plastic deformation progresses.[^R0104]
- In classical plasticity all plastic work is dissipated when Z=1, so the stored fraction is zero in that idealisation.[^R0104]
- Plastic work is converted to temperature rise via the specific heat, roughly 2 C per 1 kJ/kg of work for steel-like materials.[^R0576]

### Use in anisotropy models
- The CPB06ex2 yield function anisotropy coefficients are given separately for several levels of plastic work per unit volume, with tabulated pW values such as 27.85 MPa and 35.52 MPa.[^R0385]
- Plastic work per unit volume is the state variable that changes the CPB06ex2 anisotropy coefficients.[^R0385]

# Equations
- Plastic work increment: $d\omega = \boldsymbol{\sigma} : d\boldsymbol{\varepsilon}^p = \sigma_y \, d\bar{\varepsilon}_y = \sigma_{pot} \, d\bar{\varepsilon}_{pot}$[^R0046], where $d\omega$ is the plastic work increment per unit volume, $\boldsymbol{\sigma}$ the stress tensor, $d\boldsymbol{\varepsilon}^p$ the plastic strain increment tensor, $\sigma_y$ the effective yield stress, $d\bar{\varepsilon}_y$ the equivalent plastic strain increment, and $\sigma_{pot}$, $d\bar{\varepsilon}_{pot}$ the potential's effective stress and strain increment.
- Plastic work per unit volume: $w_{vol}=\int_0^{\bar\varepsilon}\bar\sigma\,d\bar\varepsilon$[^R0576], where $w_{vol}$ is the plastic work per unit volume, $\bar\sigma$ the flow stress and $\bar\varepsilon$ the effective strain.

# Practical guidance
- Use accumulated plastic work rather than equivalent plastic strain when comparing measured data from different tests, to avoid converting to equivalent quantities.[^R0046]

# Related concepts

- [equivalent plastic strain](/plasticity/equivalent-plastic-strain.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [evolutionary yield function](/plasticity/evolutionary-yield-function.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [free energy](/plasticity/free-energy.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [effective stress](/plasticity/effective-stress.md)
- [effective strain](/plasticity/effective-strain.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 3, 4, 8, 27
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 22
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 6
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5, 9
