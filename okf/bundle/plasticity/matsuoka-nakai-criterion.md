---
type: Model
title: matsuoka-nakai criterion
description: Soil yield criterion based on the mobilized plane where shear-to-normal stress ratio is maximum; circumscribes Mohr-Coulomb in dry soils.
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

Soil yield criterion based on the mobilized plane where shear-to-normal stress ratio is maximum; circumscribes Mohr-Coulomb in dry soils.

# Key facts

- The Matsuoka-Nakai criterion circumscribes the Mohr-Coulomb criterion for dry soils when the parameter mu equals sqrt(2/3) times tan of the friction angle.[^R0077]

# Equations

- $F_y=(9-\mu^2)I_3-(I_1I_2)... =0$ — Matsuoka-Nakai yield function in terms of stress invariants I1, I2, I3 of effective stress, with mu the maximum shear-to-normal stress ratio on the mobilized plane[^R0077]

# Related concepts

- [mohr-coulomb yield criterion](/plasticity/mohr-coulomb-yield-criterion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 295, 296
