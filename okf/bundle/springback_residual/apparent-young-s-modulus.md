---
type: Property
title: apparent young's modulus
description: Slope of the unloading stress-strain curve, used to represent nonlinear unloading behaviour, which increases after stress relaxation.
tags: []
sources:
- id: R0400
  resource: /references/R0400.md
  title: 'Time-Dependent Springback of Various Sheet Metals: An Experimental Study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Slope of the unloading stress-strain curve, used to represent nonlinear unloading behaviour, which increases after stress relaxation.

# Key facts

- Apparent Young's modulus during unloading increased with stress relaxation time, by about 2.9% (CP-Ti), 5.0% (Mg alloy), 2.6% (steel) and 1.6% (Al alloy) at 600 min.[^R0400]
- A change in apparent Young's modulus has a non-negligible effect on springback amount, so it should be considered with stress relaxation.[^R0400]

# Equations

- $\sigma_u = \Delta\sigma_u / E_u$ — Estimated elastic recovery strain: stress drop during relaxation divided by the apparent Young's modulus during unloading (sigma_u is the stress at the start of unloading, Delta sigma_u its decrease, E_u the apparent modulus).[^R0400]

# Related concepts

- [springback](/springback_residual/springback.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)
- [holding-time dependency of springback](/springback_residual/holding-time-dependency-of-springback.md)

[^R0400]: Time-Dependent Springback of Various Sheet Metals: An Experimental Study (2020), p. 4, 5, 7
