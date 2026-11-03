---
type: Property
title: viscosity pressure and temperature dependence
description: Lubricant viscosity changes strongly with pressure and temperature in forming, potentially by orders of magnitude, and must be included in film and friction models.
tags: []
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Lubricant viscosity changes strongly with pressure and temperature in forming, potentially by orders of magnitude, and must be included in film and friction models.

# Key facts

- A typical mineral oil viscosity doubles with each pressure increase of 35 MPa and halves with each temperature increase of 15 C.[^R0455]
- Viscous shear heating within the film creates large viscosity variations across the film, which invalidates the isothermal Reynolds equation; thermal effects make film thickness peak near 0.5 m/s and then decline with speed.[^R0455]
- Viscosity increase due to pressure tends to increase friction in the work zone, while heating from viscous shear or plastic deformation tends to reduce friction.[^R0455]

# Equations

- $\mu=\mu_s\exp(\gamma p-\alpha(T-T_s))$ — Viscosity model: mu viscosity at pressure p and temperature T, mu_s viscosity at zero pressure and surface temperature Ts, gamma pressure coefficient, alpha temperature coefficient (reconstructed form, text equation not fully legible)[^R0455]

# Related concepts

- [film thickness](/tribology/film-thickness.md)
- [lubrication regime](/tribology/lubrication-regime.md)
- [friction stress](/tribology/friction-stress.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 164, 165, 166, 167, 168
