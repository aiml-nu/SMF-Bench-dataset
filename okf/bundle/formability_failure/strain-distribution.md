---
type: Phenomenon
title: strain distribution
description: Spatial distribution of radial and circumferential strain across a stretched or formed sheet, which governs how far a part can be stretched before local fracture and is used to check formability and validate models.
tags:
- strain distribution
- formability
- stretching
- fracture
- friction
- sheet metal
sources:
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain distribution describes how radial and circumferential strains vary spatially across a stretched or formed sheet. It determines how far a part can be stretched before local fracture occurs. It is also used to check formability and to validate models against measurements.

# Key facts
- Stretching depth is limited by how strain is distributed; at the same peak strain, a more uniform strain distribution gives greater pole height at fracture. [^R0332]
- Soft brass showed very uniform thickness strain because radial and circumferential peaks balanced, giving the greatest stretching limit among the materials tested; aluminum showed the most nonuniform thickness strain. [^R0332]
- Higher friction increases the reaction to the stretching load and lowers strain at the pole, moving the fracture site away from the pole. [^R0332]
- In Woo's soft copper deep drawing test, the rigid-plastic FEM matched flange thickness and circumferential strains well, while over the punch head it overpredicted straining. [^R0456]

# Practical guidance
- Favor a more uniform strain distribution, since it extends the stretching limit at a given peak strain. [^R0332]
- Control friction, since higher friction shifts the fracture site away from the pole. [^R0332]
- Compare predicted and measured strains across the part, noting that models may overpredict straining over the punch head. [^R0456]

# Related concepts

- [punch stretching](/formability_failure/punch-stretching.md)
- [fracture strain](/formability_failure/fracture-strain.md)
- [friction](/tribology/friction.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [rigid-plastic finite element method](/process_design_simulation/rigid-plastic-finite-element-method.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 44, 48, 57
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 359, 360
