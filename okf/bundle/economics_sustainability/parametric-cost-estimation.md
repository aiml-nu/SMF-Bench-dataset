---
type: Operation
title: parametric cost estimation
description: Estimating cost from a simple product attribute such as weight or power, using correlations from past products of similar complexity.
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

Estimating cost from a simple product attribute such as weight or power, using correlations from past products of similar complexity.

# Key facts

- Parametric estimates can achieve roughly 30% accuracy provided recent product design evolution has not been extensive.[^R0533]
- Weight serves as a surrogate for cost for a given level of complexity; for example, large steam-cycle coal power plants cost about $1500/kW to build.[^R0533]
- Parametric methods are often the only option in concept assessment because little must be known about the product.[^R0533]
- If a proposed product falls outside the domain of the correlation model, the parametric approach is of little use.[^R0533]

# Equations

- $W_{TO}=W_E+W_F+W_{PL}+W_{crew}+M_{tfo}W_{TO}$ — Total aircraft weight equals empty weight plus fuel, payload, crew weight and trapped fuel and oil fraction (M_tfo, typically 0.001 to 0.005) times total weight.[^R0533]
- $\log_{10} W_E = \{\log_{10} W_{TO} - A\}/B$ — Empirical correlation between empty weight W_E and total weight W_TO with coefficients A and B specific to the aircraft type.[^R0533]

# Related concepts

- [manufacturing cost estimating](/economics_sustainability/manufacturing-cost-estimating.md)
- [domain limitation](/economics_sustainability/domain-limitation.md)

[^R0533]: Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation) (2010), p. 2, 3
