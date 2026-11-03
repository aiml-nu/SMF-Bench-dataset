---
type: Operation
title: empirical cost estimation
description: Estimating cost by identifying design features and applying statistical correlations from costs of past designs; the most common method but subject to feature mapping problems.
tags: []
sources:
- id: R0533
  resource: /references/R0533.md
  title: 'Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Estimating cost by identifying design features and applying statistical correlations from costs of past designs; the most common method but subject to feature mapping problems.

# Key facts

- Empirical methods work well only when product features map unambiguously to features of prior designs and costs map unambiguously to design features.[^R0533]
- Empirical methods are useful for rough ranking of design costs, but their accuracy on new data is rarely published; a common accuracy goal is 15 to 25%.[^R0533]
- The feature mapping problem means the same design feature can be made by many processes, so empirical methods have limited accuracy and make risk difficult to assess.[^R0533]
- Empirical die cost estimation for sheet metal dies uses die set cost scaling with usable area, and die labor hours depending on part complexity, production volume and material strength.[^R0533]

# Equations

- $C_{ds}=120+0.36A_u$ — Basic die set cost in US dollars, where A_u is usable die area in cm^2.[^R0533]
- $X_p=(P/L)(P/W)$ — Part complexity for die estimation, where P is profile perimeter (cm), L and W are the over length and width (cm) of the smallest rectangle surrounding the punch.[^R0533]
- $M_{po}=30+0.56X_p^{2/3}$ — Basic manufacturing labor points for a die set (hours) as a function of part complexity X_p.[^R0533]
- $M_p=f_d f_{LW} M_{po}$ — Corrected die labor hours, where f_d is the die plate thickness correction and f_LW the plate size and complexity correction.[^R0533]

# Related concepts

- [feature mapping problem](/economics_sustainability/feature-mapping-problem.md)
- [stamping die](/tooling_equipment/sheet-metal-die.md)
- [domain limitation](/economics_sustainability/domain-limitation.md)

[^R0533]: Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation) (2010), p. 2, 3, 4
