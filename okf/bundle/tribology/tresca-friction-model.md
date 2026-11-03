---
type: Model
title: Tresca friction model
description: Tresca model gives friction shear stress as a fraction of the shear flow stress of the softer body; used at high contact pressure.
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

Tresca model gives friction shear stress as a fraction of the shear flow stress of the softer body; used at high contact pressure.

# Key facts

- Tresca friction is recommended at high contact pressure because the Coulomb coefficient cannot stay constant once friction shear stress reaches the shear flow stress k.[^R0317]
- The friction factor m ranges from 0 to 1; m = 1 is sticking and m = 0 is frictionless, and good lubrication lowers m.[^R0317]
- The Tresca friction shear stress is limited to the shear flow stress k; at sticking the workpiece shears in a subsurface layer.[^R0317]

# Equations

- $\tau = m k$ — Tresca friction shear stress; m friction factor (0 to 1), k shear flow stress of softer material.[^R0317]
- $\tau = m \frac{\sigma_0}{\sqrt{3}}$ — Tresca friction in terms of uniaxial flow stress sigma_0 under von Mises criterion.[^R0317]

# Related concepts

- [coulomb friction model](/tribology/coulomb-friction-model.md)
- [friction factor](/tribology/friction-factor.md)
- [lubrication](/tribology/lubrication.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 155, 156
