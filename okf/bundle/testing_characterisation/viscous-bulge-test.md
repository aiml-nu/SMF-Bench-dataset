---
type: Test Method
title: viscous bulge test
description: Hydraulic bulge test with silicone punch giving a balanced biaxial stress state to determine equibiaxial yield stress and biaxial R-value.
tags: []
sources:
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hydraulic bulge test with silicone punch giving a balanced biaxial stress state to determine equibiaxial yield stress and biaxial R-value.

# Key facts

- Equibiaxial yield stress is calculated from the dome pressure p, dome radius rb and dome top thickness tb as sigma_b = p*rb/(2*tb).[^R0502]
- The biaxial reference point gave yield stress of about 1136 MPa at strain 0.075 and a biaxial R-value of 1.02.[^R0502]

# Equations

- $\sigma_b = \frac{p \, r_b}{2 t_b}$ — Equibiaxial yield stress; p is pressure, r_b is radius of curvature of dome, t_b is thickness at dome top[^R0502]

# Related concepts

- [lankford parameter](/plasticity/lankford-parameter.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 5, 6, 9
