---
type: Operation
title: deviation mapping
description: Smoothing transfer of blank node deviations to die tool nodes using a radius-weighted linear decreasing function, avoiding inverted tool elements.
tags: []
sources:
- id: R0088
  resource: /references/R0088.md
  title: A method for modifying the forming tool geometry in order to compensate for springback effects
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Smoothing transfer of blank node deviations to die tool nodes using a radius-weighted linear decreasing function, avoiding inverted tool elements.

# Key facts

- Mapping the deviation of the closest blank node directly to the tool is not robust and can create inverted elements on the tool, so a smoothing function is applied.[^R0088]
- The weighting function decreases linearly from 1 at zero distance to 0 at the radius R, and R should be about the size of the blank elements.[^R0088]

# Equations

- $e_{tool}=\frac{\sum_i f(r_i)\,e_i}{\sum_i f(r_i)}$ — Deviation assigned to a die node as the weighted average of blank node deviations e_i within radius R, with weights f(r_i) that decrease linearly to zero at R (reconstructed form; symbols are as described in the text)[^R0088]

# Related concepts

- [iterative compensation method](/process_design_simulation/iterative-compensation-method.md)
- [finite element mesh](/process_design_simulation/finite-element-mesh.md)

[^R0088]: A method for modifying the forming tool geometry in order to compensate for springback effects (2003), p. 5, 6
