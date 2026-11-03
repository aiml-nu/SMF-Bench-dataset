---
type: Model
title: marciniak kuczynski theory
description: Localized necking theory that models instability as growth of a narrow thickness-heterogeneity band, used to predict forming limit diagrams under plane stress.
tags:
- marciniak-kuczynski
- necking
- forming limit diagram
- tensile instability
- plane stress
- sheet metal
aliases:
- marciniak-kuczynski theory
sources:
- id: R0285
  resource: /references/R0285.md
  title: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths
- id: R0574
  resource: /references/R0574.md
  title: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Marciniak-Kuczynski (M-K) theory is a localized necking model in which necking develops from a narrow band of initial thickness heterogeneity in the sheet [^R0285][^R0574]. It is used to compute forming limit diagrams (FLDs) under plane stress and is treated as the basis for the detailed treatment of tensile instability in the book [^R0574]. The model is a theory of tensile instability in sheet metal used to predict forming limits [^R0574].

# Key facts

### Model assumptions
- Necking is assumed to develop from a local region of initial heterogeneity, modelled as a narrow inclined band across the sheet [^R0285].
- The model uses J2 flow theory with a rigid-plastic, isotropic, incompressible material under plane stress [^R0285].

### Predictions and outputs
- The model yields a complete description of necking under various plane stress conditions [^R0285].
- Applied to complex strain paths, the model predicts premature instability and three regions in principal strain space bounded by the minimum and maximum FLDs [^R0285].

### Instability criterion
- Instability is defined by a critical ratio of strain rates between the necking region and the homogeneous region, which is a reversible strain rate criterion [^R0285].

# Equations
- Instability criterion: $\frac{d\varepsilon_a}{d\varepsilon_b} = \text{constant}$, where $d\varepsilon_a$ is the strain increment in the homogeneous region a and $d\varepsilon_b$ is the strain increment in the groove (necking) region b [^R0285].

# Practical guidance
- Not stated in the notes.

# Related concepts

- [localized necking](/formability_failure/localized-necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [initial imperfection](/formability_failure/initial-imperfection.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [tensile instability](/formability_failure/tensile-instability.md)

[^R0285]: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths (1984), p. 1, 2, 3, 6, 8
[^R0574]: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
