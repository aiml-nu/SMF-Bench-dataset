---
type: Model
title: hora criterion
description: Modified Maximum Force Criterion (MMFC, Hora 06/96) extending Considere to biaxial states to predict localized necking on both sides of the FLD, applicable to the right-hand side.
tags: []
sources:
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Modified Maximum Force Criterion (MMFC, Hora 06/96) extending Considere to biaxial states to predict localized necking on both sides of the FLD, applicable to the right-hand side.

# Key facts

- Hora's criterion extends Considere's formula to biaxial stress states, treating major stress as a function of major strain and strain-path ratio beta, and predicts localization on both sides of the FLD.[^R0337]
- Hora's criterion describes the right-hand (expansion) side of the FLD well and is an extension of Considere, not Swift.[^R0337]
- Hora's criterion can become singular when used with yield criteria that have plane facets; it is undefined when d beta/d alpha is zero.[^R0337]
- The Hora criterion's forming limit is affected by anisotropy: increasing r0 lowers both sides of the FLD, while increasing r90 mainly raises the left side.[^R0337]

# Equations

- $\frac{d\sigma_1}{d\varepsilon_1}=\frac{\partial\sigma_1}{\partial\varepsilon_1}+\frac{\partial\sigma_1}{\partial\beta}\frac{\partial\beta}{\partial\varepsilon_1}=\sigma_1$ — Modified Maximum Force Criterion: major stress sigma1 as function of major strain epsilon1 and strain path beta.[^R0337]

# Related concepts

- [considere criterion](/formability_failure/considere-criterion.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [maximum force criterion](/formability_failure/maximum-force-criterion.md)
- [localized necking](/formability_failure/localized-necking.md)

[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 8, 9, 10
