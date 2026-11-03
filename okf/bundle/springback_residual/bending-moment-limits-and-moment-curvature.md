---
type: Model
title: bending moment limits and moment curvature
description: 'Moment-curvature relations for pure bending: elastic limit moment S t^2/6, fully plastic moment S t^2/4 for rigid perfectly plastic material, and a power-law general relation with a bend ratio.'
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

Moment-curvature relations for pure bending: elastic limit moment S t^2/6, fully plastic moment S t^2/4 for rigid perfectly plastic material, and a power-law general relation with a bend ratio.

# Key facts

- Elastic bending ends when the outer fibre reaches plane strain yield; the limiting elastic moment per unit width is M_e = S t^2/6 and the curvature then is 2S/(E' t).[^R0412]
- For a rigid perfectly plastic sheet the fully plastic moment per unit width is M_p = S t^2/4, so M_p/M_e = 3/2.[^R0412]
- Worked example: a 2 mm aluminium sheet with flow stress 120 MPa has S about 138.6 MPa, M_e about 92.3 N per mm width, and E' about 76.9 GPa (E = 70 GPa, nu = 0.3) giving a limiting radius of about 0.56 m.[^R0412]
- For a power-law hardening material in pure bending, the moment per unit width depends on sigma_1 at distance y and on the bend ratio rho/t, giving a smooth moment-curvature curve; n = 0 reduces to the fully plastic case and n = 1 to elastic bending.[^R0412]

# Equations

- $M_e=\frac{S t^2}{6}$ — limiting elastic moment per unit width; t sheet thickness, S plane strain flow stress[^R0412]
- $M_p=\frac{S t^2}{4}$ — fully plastic moment per unit width for rigid perfectly plastic bending[^R0412]
- $\frac{M}{I_n}=\frac{\sigma_1}{y^n}=\frac{K'}{\rho^{n}}$ — general moment relation for power-law hardening; I_n a section coefficient depending on n, K' strength coefficient, rho bend radius[^R0412]

# Related concepts

- [plane strain bending](/plasticity/plane-strain-bending.md)
- [neutral axis](/plasticity/neutral-axis.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [springback](/springback_residual/springback.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 200, 201, 202, 203
