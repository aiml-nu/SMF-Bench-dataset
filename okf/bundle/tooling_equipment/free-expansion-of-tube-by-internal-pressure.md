---
type: Phenomenon
title: free expansion of tube by internal pressure
description: Plane-strain bulging of a tube under internal pressure with no axial force, where pressure peaks and the tube then localises and splits.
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

Plane-strain bulging of a tube under internal pressure with no axial force, where pressure peaks and the tube then localises and splits.

# Key facts

- Free expansion of a tube is treated as plane strain with axial strain zero, alpha equal to one half and beta equal to zero.[^R0412]
- Pressure reaches a maximum when the hoop strain equals half the strain hardening exponent n; splitting in the locally swelled region occurs at a hoop strain near n.[^R0412]
- Strain hardening raises pressure, while wall thinning and radius growth both reduce it, so a maximum pressure is reached.[^R0412]

# Equations

- $P=\frac{2}{\sqrt{3}}\,K\left(\frac{2}{\sqrt{3}}\ln\frac{r}{r_0}\right)^n\frac{t_0 r_0}{r^2}$ — Internal pressure for free tube expansion, where K is strength coefficient, n strain hardening exponent, r0 and r the original and current radius, and t0 the initial thickness.[^R0412]
- $\sigma_\bar=K\bar\varepsilon^n,\quad \bar\varepsilon=\frac{2}{\sqrt{3}}\varepsilon_\theta$ — Holloman power-law flow stress and effective strain under plane strain, where sigma-bar is effective stress, epsilon-bar effective strain and epsilon_theta hoop strain.[^R0412]

# Related concepts

- [hydroforming](/tooling_equipment/hydroforming.md)
- [plane strain](/plasticity/plane-strain.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 263, 264, 265, 266
