---
type: Operation
title: Newton-Raphson integration of slip rate
description: Implicit time integration with tangent modulus method used to solve nonlinear slip-rate equations in the user material subroutine.
tags: []
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Implicit time integration with tangent modulus method used to solve nonlinear slip-rate equations in the user material subroutine.

# Key facts

- An implicit scheme with Newton-Raphson iteration was used, converging when the residual is below 1e-6.[^R0013]
- The maximum time increment was 0.05 s for tensile loading, 100 s for strain dwells under 1000 hours, 100000 s for strain dwells over 10000 hours, and 10000 s for load dwells.[^R0013]

# Related concepts

- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 14, 26, 29
