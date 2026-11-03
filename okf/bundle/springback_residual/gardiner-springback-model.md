---
type: Model
title: Gardiner springback model
description: Analytical springback relation for an elastic-perfectly plastic material, widely used as a first approximation.
tags: []
sources:
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analytical springback relation for an elastic-perfectly plastic material, widely used as a first approximation.

# Key facts

- The Gardiner model assumes an elastic-perfectly plastic material and ignores strain hardening, so it is only a first approximation for hardened materials.[^R0392]

# Equations

- $\frac{R_i}{R_f} = 4\left(\frac{R_i\sigma_y}{Et}\right)^3 - 3\left(\frac{R_i\sigma_y}{Et}\right) + 1$ — Ratio of initial to final radius for perfectly plastic material; sigma_y yield stress, E modulus, t thickness.[^R0392]

# Related concepts

- [springback](/springback_residual/springback.md)
- [yield stress](/plasticity/yield-stress.md)
- [modulus of elasticity](/plasticity/modulus-of-elasticity.md)

[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 3, 4
