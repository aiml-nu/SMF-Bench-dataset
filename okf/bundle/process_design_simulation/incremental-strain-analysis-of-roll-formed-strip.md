---
type: Model
title: incremental strain analysis of roll formed strip
description: Step-by-step numerical calculation of membrane and bending strain increments in strip elements moving along the deformed surface between stands.
tags: []
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Step-by-step numerical calculation of membrane and bending strain increments in strip elements moving along the deformed surface between stands.

# Key facts

- Longitudinal membrane strain increment equals change of element length minus previous length, divided by previous length; transverse increment is defined similarly using element width.[^R0491]
- Bending strain increments are proportional to distance from the neutral surface times the change in curvature.[^R0491]
- The longitudinal force is checked against the inter-stand tension at each step, and the step position is amended until they match.[^R0491]

# Equations

- $(d\varepsilon_{xm})_{kj}=(\Delta\ell_{kj}-\Delta\ell_{k-1,j})/\Delta\ell_{k-1,j}$ — Longitudinal membrane strain increment of element j at step k[^R0491]
- $(d\varepsilon_{xb})_{kj}=\eta\{1/\zeta_{x,kj}-1/\zeta_{x,k-1,j}\}$ — Longitudinal bending strain increment; eta is distance from neutral surface, zeta is curvature radius[^R0491]

# Related concepts

- [power of deformation](/process_design_simulation/power-of-deformation.md)
- [shape function in roll forming deformation model](/process_design_simulation/shape-function-in-roll-forming-deformation-model.md)

[^R0491]: Roll Forming Handbook (2005), p. 163, 164
