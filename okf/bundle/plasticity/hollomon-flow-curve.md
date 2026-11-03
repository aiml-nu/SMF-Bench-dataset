---
type: Equation
title: hollomon flow curve
description: Power-law flow curve used to describe strain hardening of the sheet materials in the simulation.
tags: []
sources:
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law flow curve used to describe strain hardening of the sheet materials in the simulation.

# Key facts

- The Hollomon flow curve was fitted from tensile tests: K=2300 MPa and n=0.0487 for UHB 20C, and K=1900 MPa with n=0.0487 for UHB 15N20.[^R0308]

# Equations

- $\sigma = K\,\varepsilon^{n}$ — True flow stress versus plastic strain, where K is the strength coefficient in MPa and n the strain-hardening exponent.[^R0308]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [work hardening](/hardening_microstructure/work-hardening.md)

[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 4
