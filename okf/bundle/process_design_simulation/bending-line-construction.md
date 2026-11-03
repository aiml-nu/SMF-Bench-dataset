---
type: Operation
title: bending line construction
description: Graphical method using moment-curvature curve to determine deflected sheet shape under a line force.
tags: []
sources:
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Graphical method using moment-curvature curve to determine deflected sheet shape under a line force.

# Key facts

- Scaled height a equals moment divided by force, a = M/P, so the moment curvature curve can be read as the sheet's height versus curvature.[^R0563]
- The change in sin of normal angle between two points equals the area under the curvature-height curve between those heights.[^R0563]

# Equations

- $\sin\alpha_B - \sin\alpha_A = \int_0^{a_B} \frac{1}{\rho}\, da$ — Change in normal angle equals area under curvature versus height; alpha normal angle, rho radius, a height.[^R0563]

# Related concepts

- [plastic hinge](/formability_failure/plastic-hinge.md)

[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 20, 21
