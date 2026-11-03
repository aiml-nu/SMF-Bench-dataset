---
type: Operation
title: coordinate mapping method
description: Algorithm projecting die nodes onto the blank element, interpolating springback from element nodes via shape functions, and offsetting the die node opposite to the springback.
tags: []
sources:
- id: R0081
  resource: /references/R0081.md
  title: Die Surface Compensation Based on the Springback
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Algorithm projecting die nodes onto the blank element, interpolating springback from element nodes via shape functions, and offsetting the die node opposite to the springback.

# Key facts

- Die nodes are projected onto the formed sheet elements, the springback at the projection point is interpolated from element node values, and the die coordinate is shifted by that springback in the opposite direction.[^R0081]
- For quadrilateral elements the R-S natural coordinate mapping uses isoparametric shape functions; for triangular elements a similar triangular coordinate mapping is used.[^R0081]

# Equations

- $x=\sum_{i=1}^{4} N_i x_i,\quad y=\sum_{i=1}^{4} N_i y_i,\quad N_i=\tfrac{1}{4}(1+r r_i)(1+s s_i)$ — Isoparametric mapping of a quadrilateral element; x,y are global coordinates, x_i,y_i element node coordinates, r,s natural coordinates, N_i shape functions.[^R0081]
- $\Delta x_p=\sum_{i=1}^{4} N_i \Delta x_i,\quad X=x_p-\Delta x_p$ — Springback of the projection point is interpolated with shape functions and subtracted from the projected position to give the compensated die coordinate; delta x_i are element node springbacks.[^R0081]

# Related concepts

- [springback](/springback_residual/springback.md)
- [die surface compensation](/springback_residual/die-surface-compensation.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [shape function](/process_design_simulation/shape-function.md)

[^R0081]: Die Surface Compensation Based on the Springback (2012), p. 2, 3, 4
