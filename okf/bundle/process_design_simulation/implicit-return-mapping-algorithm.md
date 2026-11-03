---
type: Operation
title: implicit return mapping algorithm
description: Numerical state update using elastic prediction and plastic correction with backward Euler integration, implemented as a UMAT in Abaqus.
tags: []
sources:
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical state update using elastic prediction and plastic correction with backward Euler integration, implemented as a UMAT in Abaqus.

# Key facts

- The return mapping algorithm with backward Euler integration gives accurate results even for single strain increments up to 30% strain, far larger than the 1% increments typical in sheet forming simulations.[^R0288]
- Semi-analytical integration of saturation-type evolution equations allows explicit update equations and reduces the nonlinear system size by about an order of magnitude.[^R0288]

# Related concepts

- [consistent tangent modulus](/process_design_simulation/consistent-tangent-modulus.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 13, 14, 15
