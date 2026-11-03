---
type: Test Method
title: strip reduction test
description: Test simulating ironing in which the strip thickness is reduced between tool pins or dies, giving severe tribological conditions with surface expansion and high pressure.
tags: []
sources:
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Test simulating ironing in which the strip thickness is reduced between tool pins or dies, giving severe tribological conditions with surface expansion and high pressure.

# Key facts

- Strip reduction tests represent severe conditions: low sliding length, high normal pressure and surface expansion.[^R0473]
- Textured tools with pockets are beneficial when pocket spacing is 2 to 4 times the pocket width, which reduces friction and improves lubrication.[^R0473]
- Acoustic emission measured during strip reduction testing can detect the onset of galling.[^R0473]

# Equations

- $\mu = \frac{F_T - 2F_N\tan(\alpha/2)}{2F_N + F_T\tan(\alpha/2)}$ — Coefficient of friction for strip reduction between cylindrical counter-samples: F_T pulling force, F_N normal force, alpha arc contact angle.[^R0473]
- $\tan\frac{\alpha}{2} = \frac{\sqrt{R(g_0-g_1)}}{4R-(g_0-g_1)}$ — Contact arc angle relation: R radius of rounded counter-sample edge, g_0 initial sheet thickness, g_1 final thickness (as printed).[^R0473]

# Related concepts

- [ironing](/plasticity/wall-ironing.md)
- [galling](/tribology/galling.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)

[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 12, 13, 14
