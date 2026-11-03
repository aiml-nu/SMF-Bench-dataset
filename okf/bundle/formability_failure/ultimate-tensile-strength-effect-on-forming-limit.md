---
type: Property
title: ultimate tensile strength effect on forming limit
description: Increasing UTS reduces FLD0 along an exponential decay trend, while increasing total elongation raises FLD0 along an exponential increase.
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

Increasing UTS reduces FLD0 along an exponential decay trend, while increasing total elongation raises FLD0 along an exponential increase.

# Key facts

- FLD0 decreases exponentially as UTS increases, so higher strength materials lose forming limit faster than linearly.[^R0412]
- FLD0 increases with total elongation along an exponential fit, so greater ductility improves the plane strain forming limit.[^R0412]

# Equations

- $FLD_0 = P + B\exp(-S\,\sigma_{UTS})$ — empirical plane strain limit; P, B, S fitting constants, sigma_UTS ultimate tensile strength[^R0412]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [total elongation](/formability_failure/total-elongation.md)
- [ultimate tensile strength](/plasticity/ultimate-tensile-strength.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 171
