---
type: Model
title: bending moment model
description: Traditional analytical springback model that computes curvature change from elastic unloading of the bending moment, using the through-thickness stress distribution.
tags: []
sources:
- id: R0070
  resource: /references/R0070.md
  title: Analytical prediction of springback based on residual differential strain during sheet metal bending
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Traditional analytical springback model that computes curvature change from elastic unloading of the bending moment, using the through-thickness stress distribution.

# Key facts

- The bending moment model defines springback as the change in curvature from the loaded state to the unloaded state, where the unloaded moment is zero.[^R0070]
- For a rectangular section, moment of inertia per unit width is t^3/12, and springback is inversely proportional to the moment, the elastic modulus and t^3.[^R0070]
- For the bending moment model with applied tension, springback gradually decreases as applied strain increases.[^R0070]

# Equations

- $\Delta(1/r) = -\frac{12 M_s}{E t^3}$ — Change in curvature on unloading; M_s is moment before unloading, E elastic modulus, t thickness.[^R0070]
- $M = \frac{E t^3}{12 r}$ — Bending moment per unit width for pure elastic bending in a rectangular section; r is bend radius.[^R0070]

# Related concepts

- [springback](/springback_residual/springback.md)
- [residual differential strain](/springback_residual/residual-differential-strain.md)
- [elastic modulus](/plasticity/elastic-modulus.md)

[^R0070]: Analytical prediction of springback based on residual differential strain during sheet metal bending (2008), p. 6, 7, 10
