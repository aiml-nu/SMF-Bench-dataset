---
type: Model
title: void growth model
description: Gurson-type porous plasticity model in which void nucleation and growth reduce the stiffness and hardening of the matrix, causing localization and ductile failure in necks.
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

Gurson-type porous plasticity model in which void nucleation and growth reduce the stiffness and hardening of the matrix, causing localization and ductile failure in necks.

# Key facts

- Under strain-controlled void nucleation, the Gurson-based critical hardening-to-flow ratio is predicted to be of the order of the void volume fraction or the volume fraction of uncracked carbide particles, at least at modest triaxiality.[^R0455]
- Gurson suggests the volume fraction of voids created per unit plastic strain is about 0.3 times the volume fraction of unbroken carbide particles, based on spheroidized steel data.[^R0455]
- Where void nucleation occurs over a narrow stress range the critical hardening ratio can be large, giving values of about 0.007, 0.10 and 0.40 for nucleation coefficients of 0.01, 0.05 and 0.10 respectively in the plane strain tension example.[^R0455]
- Yamamoto found that localization strain of a porous material is strongly sensitive to porosity non-uniformity; plane strain ductility is lower than axisymmetric ductility, with the ratio increasing as the hardening exponent decreases.[^R0455]

# Related concepts

- [localization condition](/formability_failure/localization-condition.md)
- [porosity](/quality_defects/porosity.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [ductility](/formability_failure/ductility.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 257, 258, 259
