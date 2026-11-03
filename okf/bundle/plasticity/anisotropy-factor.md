---
type: Property
title: anisotropy factor
description: Lankford R value defined as the ratio of width to thickness plastic strains in a uniaxial tensile test.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Lankford R value defined as the ratio of width to thickness plastic strains in a uniaxial tensile test.

# Key facts

- R equals 1 for isotropic material; R above 1 means the material contracts more in width than thickness, which favors deep drawing.[^R0317]

# Equations

- $R = \frac{\varepsilon_w}{\varepsilon_t} = \frac{\ln(w_1/w_0)}{\ln(t_1/t_0)}$ — Anisotropy factor; w0, w1 widths and t0, t1 thicknesses before and after the tensile test.[^R0317]

# Related concepts

- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [earing](/quality_defects/earing.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 442, 443
