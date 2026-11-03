---
type: Model
title: pseudo-NURBS
description: Modified NURBS representation that adds a time parameter so ram displacement is a function of normalized time, enabling optimization of ram motion through weights and knots.
tags: []
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Modified NURBS representation that adds a time parameter so ram displacement is a function of normalized time, enabling optimization of ram motion through weights and knots.

# Key facts

- A non-periodic knot vector repeats the first and last knots with multiplicity k+1 and for planar curves takes the form {0,0,0,...,1,1,1} with u0=0 and um=1.[^R0406]
- Velocity and acceleration at the start and end of a stamping cycle are constrained to zero.[^R0406]
- Changing a control point affects the curve only over its local knot span (locality property of NURBS).[^R0406]

# Equations

- $c(u)=\frac{\sum_{i=0}^{n}N_{i,k}(u)\,\omega_i P_i}{\sum_{i=0}^{n}N_{i,k}(u)\,\omega_i}$ — NURBS curve point; P_i control points, omega_i positive weights, N_{i,k} B-spline basis functions of degree k-1.[^R0406]

# Related concepts

- [ram motion](/process_design_simulation/ram-motion.md)
- [servo mechanical press](/tooling_equipment/servo-mechanical-press.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 178, 179
