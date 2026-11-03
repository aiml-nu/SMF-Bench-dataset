---
type: Model
title: gurson-tvergaard-needleman damage model
description: Porous plasticity damage model (GTN) that links void volume fraction growth and coalescence to ductile failure and FLC prediction.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Porous plasticity damage model (GTN) that links void volume fraction growth and coalescence to ductile failure and FLC prediction.

# Key facts

- The GTN model deforms the sheet plastically and describes failure by void evolution, including void nucleation and coalescence.[^R0407]
- In GTN-based FLC prediction, the limit strains are the major and minor strains of an element when its void volume fraction reaches a final value fF (0.15 in one calibration).[^R0407]
- Using GTN with Hill 1948 anisotropy on AA6016-T4 gave FLC predictions in better agreement with experiments than M-K and MMFC models, especially on the right branch.[^R0407]

# Equations

- $\sigma_Y(\varepsilon^p)=525.8\,(0.113+\varepsilon^p)^{0.27}$ — Swift hardening law for AA6016-T4 used in the GTN study; sigma_Y is flow stress in MPa and epsilon^p is equivalent plastic strain.[^R0407]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [void growth](/formability_failure/void-growth.md)
- [necking](/formability_failure/necking.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 264, 265, 266, 267
