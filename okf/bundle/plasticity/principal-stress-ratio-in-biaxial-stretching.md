---
type: Property
title: principal stress ratio in biaxial stretching
description: Stress ratio alpha relates the second principal stress to the first; equibiaxial tension gives alpha = 1, and a thinner groove region develops a slightly different alpha.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stress ratio alpha relates the second principal stress to the first; equibiaxial tension gives alpha = 1, and a thinner groove region develops a slightly different alpha.

# Key facts

- In the uniform region under equibiaxial tension alpha is taken as 1, so sigma 1 equals the effective stress from the von Mises relation.[^R0412]
- In the groove region, with an initial thickness ratio f0 of 0.995, the stress ratio alpha works out to about 0.99, slightly below 1, so the groove is biaxial but not equibiaxial.[^R0412]
- Groove major stress is found from the uniform-region stress divided by f0, since f equals the groove-to-uniform thickness ratio, giving sigma 1B of about 199.9 MPa from sigma 1A of 198.9 MPa.[^R0412]

# Equations

- $\frac{\bar{\sigma}}{\sqrt{1-\alpha+\alpha^2}}=\sigma_1$ — von Mises relation linking effective stress sigma-bar to the major principal stress sigma_1 for stress ratio alpha[^R0412]
- $\sigma_{1B}=\sigma_{1A}/f_0$ — groove major stress from uniform-region major stress and thickness ratio factor f0[^R0412]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [Marciniak-Kuczynski analysis](/formability_failure/marciniak-kuczynski-analysis.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 188, 189
