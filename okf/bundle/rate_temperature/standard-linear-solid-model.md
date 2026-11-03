---
type: Model
title: standard linear solid model
description: Single spring-dashpot branch viscoelastic model, also called Zener or three-parameter model.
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

Single spring-dashpot branch viscoelastic model, also called Zener or three-parameter model.

# Key facts

- The standard linear solid model is a special case of the generalized Maxwell model with only one spring-dashpot branch.[^R0077]
- The branch viscosity relates to stiffness and relaxation time by eta1 = tau1 G1.[^R0077]

# Equations

- $\eta_1=\tau_1 G_1$ — Viscosity of the single dashpot from relaxation time tau_1 and branch stiffness G_1.[^R0077]

# Related concepts

- [generalized maxwell model](/rate_temperature/generalized-maxwell-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 258
