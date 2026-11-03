---
type: Model
title: yoshida-uemori model
description: Cyclic plasticity kinematic hardening model used in FEM to reproduce work hardening under tension-compression and to predict springback.
tags: []
sources:
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Cyclic plasticity kinematic hardening model used in FEM to reproduce work hardening under tension-compression and to predict springback.

# Key facts

- Stress-strain behavior under uniaxial and cyclic tension-compression of NSSC 2120 is reproduced well by the Yoshida-Uemori model in the PAM-STAMP 2G solver.[^R0401]
- Springback predicted with material parameters from the Yoshida-Uemori model matches experimental draw-bending results with high accuracy.[^R0401]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [springback](/springback_residual/springback.md)

[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 3, 5
