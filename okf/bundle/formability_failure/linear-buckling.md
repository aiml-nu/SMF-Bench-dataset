---
type: Phenomenon
title: linear buckling
description: Stability loss predicted by solving an eigenvalue problem for the multiplier of a unit stationary load state.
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

Stability loss predicted by solving an eigenvalue problem for the multiplier of a unit stationary load state.

# Key facts

- Linear buckling is a two-step analysis: a stationary solve with a unit load, then an eigenvalue problem whose eigenvalue lambda multiplies the original load to give the critical buckling load.[^R0077]

# Equations

- $(K_L+\lambda K_{NL}(u_0))u=0$ — Linear buckling eigenvalue problem; K_L linear stiffness, K_NL geometric stiffness, lambda critical load multiplier.[^R0077]

# Related concepts

- [eigenfrequency](/process_design_simulation/eigenfrequency.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 370
