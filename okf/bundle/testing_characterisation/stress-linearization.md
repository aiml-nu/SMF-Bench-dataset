---
type: Operation
title: stress linearization
description: Postprocessing procedure that approximates through-thickness stress along a stress classification line by an equivalent linear distribution (membrane plus bending) for stress intensity assessment.
tags:
- stress linearization
- stress classification line
- membrane stress
- bending stress
- stress intensity
- postprocessing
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
Stress linearization is a postprocessing operation that approximates the through-thickness stress along a stress classification line by an equivalent linear distribution, as in shell theory. The result is split into membrane and linear bending components, which are used to evaluate stress intensity in the same way as shell results.[^R0077]

# Key facts

### Applications and workflow
- Stress linearization is common in pressure vessel analysis, reinforcement design for concrete structures and fatigue analysis of welds.[^R0077]
- It is a pure postprocessing operation; the nodes create variables that can be added after the main analysis, requiring an Update Solution to become available.[^R0077]
- A stress classification line is defined by a straight line of edges from one free boundary to another; a new line can be evaluated by an update of the solution without recomputing the solution.[^R0077]

### Coordinate system
- In 3D the stress components along the classification line are expressed in a local frame whose x1 axis follows the line; the x2 orientation is chosen perpendicular to the line.[^R0077]
- In 3D the local coordinate system is defined with the first axis along the line and the second axis set by a reference point or orientation vector, with the third axis orthogonal to both.[^R0077]

### Membrane and bending components
- Membrane stress is the average of each stress component along the stress classification line of length L.[^R0077]
- The bending stress is linear along the line with zero value at its midpoint, and its maximum is set so the linear distribution has the same moment as the true distribution.[^R0077]

### Stress intensity
- Stress intensity, equal to the Tresca effective stress, is the worst case of the difference between the two largest and smallest principal stresses at the two ends of the line.[^R0077]
- When computing principal stresses at line ends, the bending part of through-thickness stresses is ignored.[^R0077]

# Equations
- Membrane stress component as average along the stress classification line: $\sigma_{m,ij} = \frac{1}{L}\int_0^L \sigma_{ij}\, dx_1$, where $\sigma_{m,ij}$ is the membrane stress component, $\sigma_{ij}$ the stress component, $L$ the line length, and $x_1$ the coordinate along the line.[^R0077]
- Stress intensity (Tresca): $\sigma_{int} = \sigma_{p1} - \sigma_{p3}$, where $\sigma_{int}$ is the stress intensity, $\sigma_{p1}$ the maximum and $\sigma_{p3}$ the minimum principal stress at the line end points.[^R0077]

# Practical guidance
- A new stress classification line can be evaluated by updating the solution rather than recomputing the solution.[^R0077]
- Add the linearization variables after the main analysis and run Update Solution to make them available.[^R0077]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [von mises stress](/plasticity/von-mises-stress.md)
- [damping](/rate_temperature/damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 184, 186, 187, 404, 405, 582, 583
