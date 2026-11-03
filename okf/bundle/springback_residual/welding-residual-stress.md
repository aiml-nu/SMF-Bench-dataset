---
type: Phenomenon
title: welding residual stress
description: Residual stresses and distortion produced by the localized thermal excursions of welding, often causing cracking and premature failure of welded structures.
tags:
- welding
- residual stress
- distortion
- fatigue
- cracking
- heat affected zone
sources:
- id: R0304
  resource: /references/R0304.md
  title: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria
- id: R0306
  resource: /references/R0306.md
  title: Introduction to Residual Stress
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Welding residual stress is the stress left in a welded structure after cooling, arising from the severe, localized thermal gradients of the welding process. Plastic strain in the weld metal and adjacent base metal produces these stresses together with local shrinkage and distortion [^R0304][^R0311]. Such stresses are commonly a cause of cracking and premature failure of welded joints [^R0304].

# Key facts

### Origin and location
- Welding plastic strain in the weld metal and nearby base metal gives rise to residual stresses as well as local shrinkage and distortion [^R0311][^R0304].
- Weld residual stress is largest along the weld length, in the weld metal and heat affected zone [^R0311].
- Weld joints are often stress concentration sites [^R0304].

### Magnitude limits
- Weld residual stress is often limited by the yield stress as the weld metal cools [^R0311].

### Prediction and measurement
- Weld stresses cannot currently be predicted a priori because of the many variables involved, so thermocouple measurements are used to determine parameters such as torch efficiency [^R0311].
- In friction and solid state welds, heat distribution and high temperature properties dominate the final residual stress, and thermal models neglecting plastic deformation can often predict stresses well [^R0311].

### Effects on service
- Welding residual stresses are commonly a cause of cracking and premature failure of welded structures [^R0304].
- Residual stresses produced by welding affect fatigue crack growth in structural steels [^R0306].
- Recent investigations of welding residual stresses on fatigue crack growth in a structural steel agree with general considerations of crack growth in residual stress fields [^R0306].

# Equations
No equations are given in the source notes.

# Practical guidance
- Because weld stresses cannot yet be predicted a priori, thermocouple measurements are used to determine parameters such as torch efficiency [^R0311].

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [plastic deformation](/plasticity/plastic-deformation.md)
- [distortion](/quality_defects/distortion.md)
- [residual stress intensity factor](/hardening_microstructure/residual-stress-intensity-factor.md)
- [fatigue crack growth rate](/formability_failure/fatigue-crack-growth-rate.md)
- [friction stir welding](/tooling_equipment/friction-stir-welding.md)
- [post-weld heat treatment](/springback_residual/post-weld-heat-treatment.md)

[^R0304]: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria (2018), p. 7, 8
[^R0306]: Introduction to Residual Stress (1987), p. 16
[^R0311]: Residual stress and its role in failure (2007), p. 22, 23, 24
