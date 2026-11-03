---
type: Model
title: J2 flow theory of plasticity
description: Incremental plasticity model in which plastic strain increments are proportional to the deviatoric stress and the stress remains on a von Mises type yield surface defined by the second invariant of the deviator.
tags: []
sources:
- id: R0276
  resource: /references/R0276.md
  title: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Incremental plasticity model in which plastic strain increments are proportional to the deviatoric stress and the stress remains on a von Mises type yield surface defined by the second invariant of the deviator.

# Key facts

- Plastic strain increments are proportional to the stress deviator components.[^R0276]
- During continued plastic deformation the stress state stays on the yield surface defined by (3/2) s_ij s_ij = sigma_y squared.[^R0276]
- In mode I, the flow theory elastic sector on the crack flanks is absent in deformation theory, so the two theories give different crack tip stress fields, while for mode II they are nearly identical.[^R0276]

# Equations

- $d\varepsilon_{ij}^{p}=\frac{3}{2}\frac{d\bar{\varepsilon}^{p}}{\bar{\sigma}}s_{ij}$ — Flow rule: plastic strain increment d epsilon^p_ij is proportional to the deviatoric stress s_ij, with equivalent stress sigma-bar and equivalent plastic strain increment d epsilon-bar^p.[^R0276]
- $\frac{3}{2}s_{ij}s_{ij}=\sigma_y^2$ — Yield surface in J2 plasticity, where s_ij is the deviatoric stress and sigma_y the current yield strength.[^R0276]

# Related concepts

- [power-law hardening material](/hardening_microstructure/power-law-hardening-material.md)
- [deformation theory of plasticity](/plasticity/deformation-theory-of-plasticity.md)
- [J-integral](/formability_failure/j-integral.md)

[^R0276]: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material (2011), p. 1, 2, 3
