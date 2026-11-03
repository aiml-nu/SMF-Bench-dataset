---
type: Model
title: Gurson void model
description: Yield function for voided ductile solids in which void volume fraction introduces a mean-stress effect on yielding and softening.
tags: []
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Yield function for voided ductile solids in which void volume fraction introduces a mean-stress effect on yielding and softening.

# Key facts

- With non-zero void volume fraction, the Gurson yield condition depends on the mean normal stress, and high triaxial tension can make the macroscopic hardening rate negative.[^R0456]

# Equations

- $\Phi=\frac{3\sigma_{ij}\sigma_{ij}}{2\bar\sigma^2}+2f\cosh\left(\frac{\sigma_{kk}}{2\bar\sigma}\right)-1-f^2=0$ — Gurson yield condition: sigma_ij macroscopic stress, sigma-bar matrix flow strength, f void volume fraction.[^R0456]

# Related concepts

- [triaxial stress state](/plasticity/triaxial-stress-state.md)
- [material instability](/formability_failure/material-instability.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 244, 246
