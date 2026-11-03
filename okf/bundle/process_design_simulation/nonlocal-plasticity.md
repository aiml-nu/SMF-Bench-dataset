---
type: Model
title: nonlocal plasticity
description: Regularisation that adds an internal length scale to plasticity so localized deformation has a finite width in finite element models.
tags: []
sources:
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Regularisation that adds an internal length scale to plasticity so localized deformation has a finite width in finite element models.

# Key facts

- The implicit gradient nonlocal plasticity model with internal length 0.15 mm was used to regularise the necking simulation.[^R0343]
- The nonlocal model causes the reaction force curve to flatten around 7 mm top displacement.[^R0343]

# Related concepts

- [strain localization](/formability_failure/strain-localization.md)
- [mesh objectivity](/process_design_simulation/mesh-objectivity.md)

[^R0343]: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library) (2023), p. 4, 7, 11
