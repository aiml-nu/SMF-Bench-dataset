---
type: Property
title: dome thickness
description: Sheet thickness at the apex of the hydraulic bulge dome, estimated analytically or by FE; used with dome radius to compute flow stress.
tags: []
sources:
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sheet thickness at the apex of the hydraulic bulge dome, estimated analytically or by FE; used with dome radius to compute flow stress.

# Key facts

- Hill's analytical estimate assumes each material point moves on a circle and gives apex thickness as t0 divided by the square root of 1 plus (2 hd/dc) squared.[^R0318]
- Chakrabarty and Alexander extended this by including the strain hardening index n, giving apex thickness t0 times (1 + (2hd/dc)^2)^(-(2-n)/2); experiments showed Hill's form deviates considerably from measured apex thickness.[^R0318]

# Equations

- $t_d=t_0\left(\frac{1}{1+(2h_d/d_c)^2}\right)^{1/2}$ — Hill apex thickness: t_d apex thickness, t_0 initial thickness, h_d dome height, d_c cavity diameter.[^R0318]
- $t_d=t_0\left(\frac{1}{1+(2h_d/d_c)^2}\right)^{(2-n)/2}$ — Chakrabarty-Alexander apex thickness including strain hardening index n.[^R0318]

# Related concepts

- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)
- [dome radius](/formability_failure/dome-radius.md)
- [membrane theory](/plasticity/membrane-theory.md)

[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 2, 3
