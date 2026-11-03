---
type: Model
title: keeler brazier semi-empirical forming limit model
description: Empirical relation giving the plane strain limit strain from sheet thickness and strain hardening exponent, used to shift the FLD.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Empirical relation giving the plane strain limit strain from sheet thickness and strain hardening exponent, used to shift the FLD.

# Key facts

- The Keeler-Brazier relation gives the plane strain limit strain e10 (%) = 23.3 + 14.13 t, with the power term 0.21 applied to the thickness t, valid for t up to about 3 mm.[^R0407]
- Assuming the FLD shape is fixed, the full FLD is obtained by translating the Keeler-Goodwin curve along the vertical axis once e10 is known.[^R0407]

# Equations

- $e_{10}(\%)=23.3+14.13\,(t)^{n}\cdot 0.21$ — Plane strain limit strain (percent) from thickness t (mm) and strain hardening exponent n as given in the source; exact grouping as printed.[^R0407]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 285
