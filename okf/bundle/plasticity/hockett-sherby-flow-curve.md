---
type: Equation
title: hockett-sherby flow curve
description: Saturation-type flow stress model used to extrapolate aluminum flow curves from tensile data.
tags: []
sources:
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Saturation-type flow stress model used to extrapolate aluminum flow curves from tensile data.

# Key facts

- The Hockett-Sherby relation was used to extrapolate flow curves for EN AW-5182 and EN AW-6016-T4 from uniaxial tensile tests in the rolling direction.[^R0475]
- Fitted parameters were yield strength 144 MPa, saturation stress 393 MPa, m 6.3, n 0.88 for EN AW-5182 and yield 123 MPa, saturation 376 MPa, m 3.3, n 0.68 for EN AW-6016-T4.[^R0475]

# Equations

- $\sigma = \sigma_s - (\sigma_s - \sigma_y)\exp(-m\varepsilon^n)$ — True flow stress sigma as function of true plastic strain epsilon; sigma_s saturation stress, sigma_y yield strength, m and n material constants.[^R0475]

# Related concepts

- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [barlat yield criterion](/plasticity/barlat-yield-criterion.md)

[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 4, 5
