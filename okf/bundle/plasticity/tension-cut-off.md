---
type: Model
title: tension cut-off
description: Rankine limit added to soil criteria because Mohr-Coulomb and Drucker-Prager overpredict tensile strength.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Rankine limit added to soil criteria because Mohr-Coulomb and Drucker-Prager overpredict tensile strength.

# Key facts

- Mohr-Coulomb and Drucker-Prager criteria predict tensile strengths larger than measured on soil samples; a Rankine tension cut-off limits the maximum principal stress to a tensile limit.[^R0077]
- The tension cut-off should be chosen below the cone tip value c cos(phi)/sin(phi) to avoid the tip; the combination is called a modified Mohr-Coulomb criterion.[^R0077]

# Equations

- $\sigma_1 - \sigma_t = 0$ — Rankine tension cut-off, sigma_1 largest principal stress, sigma_t tensile limit[^R0077]

# Related concepts

- [mohr-coulomb yield criterion](/plasticity/mohr-coulomb-yield-criterion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 297, 298
