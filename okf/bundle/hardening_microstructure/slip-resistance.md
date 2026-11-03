---
type: Property
title: slip resistance
description: Resistance to slip on a crystal slip system, set by dislocation density and interactions between slip systems; controls the flow stress.
tags: []
sources:
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Resistance to slip on a crystal slip system, set by dislocation density and interactions between slip systems; controls the flow stress.

# Key facts

- In the clone model the slip resistance equals an initial slip resistance g0 plus a term proportional to shear modulus, Burgers vector and the square root of the weighted sum of dislocation densities, with material constant A = 0.4.[^R0006]
- Initial slip resistance g0 was 42.5 for clone 1 and 45.5 for clone 5 and was the parameter that set the different yield stress; initial dislocation density also differed between clones.[^R0006]

# Equations

- $g^\alpha=g_0+A\mu b\sqrt{\sum_{\beta=1}^{N}H^{\alpha\beta}\rho^\beta}$ — Slip resistance on slip system alpha; g0 initial resistance, A material constant, mu effective shear modulus, b Burgers vector, H interaction matrix, rho dislocation density.[^R0006]

# Related concepts

- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [hardening](/hardening_microstructure/hardening.md)
- [flow stress](/plasticity/flow-stress.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)

[^R0006]: Microstructure Clones (2025), p. 12, 13
