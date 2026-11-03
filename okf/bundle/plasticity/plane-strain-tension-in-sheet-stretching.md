---
type: Model
title: plane strain tension in sheet stretching
description: Relation between major tension T1 and major strain epsilon 1 for plane strain stretching with a power-law hardening material.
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

Relation between major tension T1 and major strain epsilon 1 for plane strain stretching with a power-law hardening material.

# Key facts

- For plane strain with power-law hardening and zero pre-strain, the major tension is proportional to the thickness and to the strain-dependent term, so the major strain can be found by iteration for a given tension.[^R0412]
- Worked example: with T1 = 340 kN/m, initial thickness 0.8 mm and hardening sigma = 700 epsilon^0.22 MPa, the major strain is about 0.06.[^R0412]

# Equations

- $T_1 = \frac{2K t_0}{\sqrt{3}}\left(\epsilon_0 + \epsilon_1\right)^n \cdot \frac{2}{\sqrt{3}}\cdot\ldots$ — Plane strain tension relation in the textual form used; T1 major tension, K strength coefficient, t0 initial thickness, n strain hardening exponent, epsilon_1 major strain, epsilon_0 pre-strain[^R0412]
- $T_1 = \frac{2K t_0}{\sqrt{3}}\cdot\frac{2}{\sqrt{3}}\,\epsilon_1^n\,e^{-\epsilon_1}$ — Simplified relation for zero pre-strain in plane strain; T1 major tension, K strength coefficient, t0 initial thickness, n hardening exponent, epsilon_1 major strain[^R0412]

# Related concepts

- [stretch ratio and drawing ratio](/formability_failure/stretch-ratio-and-drawing-ratio.md)
- [tension in plane strain stretching over die and punch radius](/process_design_simulation/tension-in-plane-strain-stretching-over-die-and-punch-radius.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 113, 114
