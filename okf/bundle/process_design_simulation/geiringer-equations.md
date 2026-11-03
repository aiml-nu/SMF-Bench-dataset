---
type: Model
title: geiringer equations
description: Velocity equations for plane plastic flow along slip lines, valid when the maximum work principle and normality rule hold; alpha and beta directions have zero extension rate.
tags: []
sources:
- id: R0117
  resource: /references/R0117.md
  title: Plane strain slip line theory for anisotropic rigid/plastic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Velocity equations for plane plastic flow along slip lines, valid when the maximum work principle and normality rule hold; alpha and beta directions have zero extension rate.

# Key facts

- Along alpha and beta slip lines the extension rate is zero, so the velocity components satisfy the Geiringer relations along each line family.[^R0117]
- Across a corner of the yield contour where the slip lines kink, the velocity components jump by a rotation of the kink angle, and the Geiringer equations remain valid along kinked slip lines.[^R0117]

# Equations

- $dv_\alpha - v_\beta\, d\phi = 0 \text{ on an } \alpha \text{ line}, \quad dv_\beta + v_\alpha\, d\phi = 0 \text{ on a } \beta \text{ line}$ — v_alpha and v_beta are velocity components along alpha and beta directions, phi is the slip line angle[^R0117]

# Related concepts

- [slip line theory](/process_design_simulation/slip-line-theory.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)

[^R0117]: Plane strain slip line theory for anisotropic rigid/plastic materials (1973), p. 5, 6
