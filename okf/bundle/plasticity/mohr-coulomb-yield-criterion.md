---
type: Model
title: mohr-coulomb yield criterion
description: Pressure-dependent yield criterion for soils and frictional materials with a conic yield surface opening along the hydrostatic axis; can be used with non-associated plastic potential.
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

Pressure-dependent yield criterion for soils and frictional materials with a conic yield surface opening along the hydrostatic axis; can be used with non-associated plastic potential.

# Key facts

- A Mohr-Coulomb or Drucker-Prager conic yield surface opens along the hydrostatic axis and is often inaccurate above a limit pressure, so an elliptic end-cap is added on the compressive side.[^R0077]
- With a non-associated plastic potential, the angle of internal friction is replaced by the dilatation angle, which is normally smaller than the friction angle.[^R0077]

# Related concepts

- [drucker-prager yield criterion](/plasticity/drucker-prager-yield-criterion.md)
- [elliptic cap](/plasticity/elliptic-cap.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 293
