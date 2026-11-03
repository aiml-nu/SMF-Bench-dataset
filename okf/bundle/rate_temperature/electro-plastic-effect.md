---
type: Phenomenon
title: electro-plastic effect
description: 'Electro-plastic effect (EPE): reduction of flow stress and internal stress in metals under electric current pulses, a non-thermal-stress-relief route used in forming.'
tags:
- electroplasticity
- flow stress
- springback
- pulsed current
- recrystallisation
- stress relief
aliases:
- electroplastic effect
sources:
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0363
  resource: /references/R0363.md
  title: 'High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The electro-plastic effect (EPE) is the reduction of flow stress and internal stress in metals when electric current pulses pass through them. It is attributed to Joule heating and/or athermal effects, and its micro-mechanisms remain debated. It is used in forming as a route to reduce the stress needed for plastic deformation.[^R0356][^R0363]

# Key facts

### Forming benefits
- EPE is used to reduce the stress required for plastic deformation and the subsequent springback by electrically assisting the material with a train of pulses during deformation.[^R0356]
- Post-forming electroplastic effect (PFEPE), applied after bending, reduced springback in AA5754 V-bends; a sharp springback drop occurred at about 800 A·ms/mm² and higher charges gave diminishing extra benefit.[^R0363]

### Mechanism
- Previous authors disagree on the micro-phenomena behind EPE, including electron wind, magneto-plasticity, the Joule effect and atomic bond dissolution; the work in one source does not resolve the mechanism.[^R0356]
- For pulse trains below about 4000 A·ms/mm² on AA5754 in tensile stress-relaxation tests, a clear force drop occurred without degrading mechanical properties, attributed mainly to dislocation rearrangement and electron-dislocation interaction.[^R0363]

### Microstructure and limits
- EPE, with or without a Joule heating contribution, tends to accelerate recrystallisation and grain growth in some cases.[^R0356]
- Pulses above about 5000 A·ms/mm² risk localized recrystallization, particularly near current entry points.[^R0363]

# Equations
- Pulse charge density is expressed in A·ms/mm² (current integrated over time per unit cross-sectional area); the thresholds above are given in these units: about 4000 A·ms/mm² (stress-relaxation force drop without property loss), about 800 A·ms/mm² (PFEPE springback drop), and about 5000 A·ms/mm² (localized recrystallization risk).[^R0363]

# Practical guidance
- Keep pulse charge below about 4000 A·ms/mm² in tensile stress-relaxation use on AA5754 to obtain the force drop without degrading mechanical properties.[^R0363]
- Avoid pulses above about 5000 A·ms/mm² to limit localized recrystallization, particularly near current entry points.[^R0363]
- For PFEPE springback reduction on AA5754, charges around 800 A·ms/mm² and higher gave the sharp drop, with diminishing extra benefit at higher charges.[^R0363]

# Related concepts

- [dislocation](/hardening_microstructure/dislocation.md)
- [joule heating](/rate_temperature/joule-heating.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [springback](/springback_residual/springback.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)
- [current density](/rate_temperature/current-density.md)

[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 2, 3, 10
[^R0363]: High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction (2025), p. 4, 5, 6
