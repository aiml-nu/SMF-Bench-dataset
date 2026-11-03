---
type: Model
title: perzyna viscoplastic model
description: Viscoplastic model like Chaboche but with stress exponent fixed at one, so strain rate is linear in overstress.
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

Viscoplastic model like Chaboche but with stress exponent fixed at one, so strain rate is linear in overstress.

# Key facts

- The Perzyna model equals the Chaboche model with the stress exponent set to one.[^R0077]
- Some authors write the Perzyna viscosity as eta = sigma_ref / A.[^R0077]

# Related concepts

- [chaboche viscoplastic model](/rate_temperature/chaboche-viscoplastic-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 334
