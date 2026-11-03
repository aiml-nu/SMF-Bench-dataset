---
type: Model
title: keeler brazier model
description: Semi-empirical equation estimating FLD0 (plane strain major limit) from thickness and hardening exponent.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Semi-empirical equation estimating FLD0 (plane strain major limit) from thickness and hardening exponent.

# Key facts

- The Keeler-Brazier relation is valid for sheet thickness below about 3 mm and depends only on n and t.[^R0412]
- The left side of the forming limit curve is obtained from epsilon1 equal to FLD0 minus epsilon2, and the right side from a relation with the square root of 1 plus epsilon2.[^R0412]

# Equations

- $FLD_0 = 23.3 + 14.13\,t\,\frac{n}{0.21}$ — Plane strain limit major strain in percent; t sheet thickness in mm, n strain hardening exponent[^R0412]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 180
