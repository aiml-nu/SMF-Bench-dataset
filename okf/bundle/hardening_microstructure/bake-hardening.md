---
type: Phenomenon
title: bake hardening
description: Bake hardening is the increase in yield strength of a pre-strained sheet metal that occurs through low-temperature aging during the paint bake cycle.
tags:
- bake hardening
- strain aging
- paint bake
- yield strength
- ULC steel
- aluminium 6xxx
sources:
- id: R0284
  resource: /references/R0284.md
  title: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0414
  resource: /references/R0414.md
  title: Recent development in aluminium alloys for the automotive industry
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bake hardening is the increase in yield stress of a pre-strained sheet that results from low-temperature aging during the paint bake cycle. It combines work hardening from forming with strain aging of interstitial solutes. The effect is relevant to ULC, BH and DP steels and to 6xxx aluminium alloys. It raises the strength of the formed part and thereby its dent resistance.[^R0284][^R0414][^R0297]

# Key facts
- Commercially quantified as the increase in yield stress after aging, i.e. the difference between the flow stress at the end of pre-deformation and the upper or lower yield stress after aging.[^R0284]
- Bake hardening combines work hardening from forming with strain aging, in which interstitial solute rearranges and segregates to dislocations during annealing.[^R0284]
- A high and fast bake hardening response during the paint bake cycle is desired to enhance dent resistance of outer panels.[^R0414]

### Steel
- Typical laboratory simulation pre-strains ULC steel by about 2-5% tensile strain, then ages at 150-200 °C for 20-30 minutes to mimic the paint bake cycle.[^R0284]
- Bake-hardening tests on BH and DP steels were performed after pre-straining by holding samples in a bake oven at 170 °C for 20 minutes.[^R0297]

### Aluminium 6xxx
- HANV6016-T4P (super-lite) gives a much higher strength after paint bake than HANV6016-T4; its yield strength after 180 °C/30 min ageing is close to that of AA6111-T4.[^R0414]
- The bake hardening response of the T4P material is faster and greater, and its as-delivered properties are comparable to T4.[^R0414]

# Equations
- $\Delta\sigma_{BH} = \sigma_{f,pre} - \sigma_{y,aged}$, where $\Delta\sigma_{BH}$ is the bake hardening increment, $\sigma_{f,pre}$ is the flow stress at the end of pre-deformation, and $\sigma_{y,aged}$ is the upper or lower yield stress after aging.[^R0284]

# Practical guidance
- Simulate the paint bake by pre-straining about 2-5% tensile strain and aging at 150-200 °C for 20-30 minutes for ULC steel.[^R0284]
- Select a material with a fast and high bake hardening response to improve outer panel dent resistance; HANV6016-T4P is cited as one such option.[^R0414]

# Related concepts

- [strain aging](/hardening_microstructure/strain-aging.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [upper yield point](/hardening_microstructure/upper-yield-point.md)
- [transient hardening](/hardening_microstructure/transient-hardening.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [aluminium alloy for automotive body sheet](/formability_failure/aluminium-alloy-for-automotive-body-sheet.md)
- [paint bake](/hardening_microstructure/paint-bake.md)

[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 1, 2
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 6
[^R0414]: Recent development in aluminium alloys for the automotive industry (2000), p. 5, 6
