---
type: Property
title: shear modulus
description: Elastic shear modulus of the cubic steel, computed from the elastic constants C11, C12 and C44, and used as the scale for dislocation stresses.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Elastic shear modulus of the cubic steel, computed from the elastic constants C11, C12 and C44, and used as the scale for dislocation stresses.

# Key facts

- For the steel model, the shear modulus G is computed as 2 times the square root of (C11 minus C12) times C44 divided by 2, with C11, C12 and C44 temperature-dependent through Einstein-type expressions.[^R0003]
- The steel density is taken as 7890 kg per cubic metre and the shear wave speed is the square root of G over density.[^R0003]

# Equations

- $G=2\sqrt{\frac{(C_{11}-C_{12})C_{44}}{2}}$ — Shear modulus from cubic elastic constants C11, C12 and C44 (Pa).[^R0003]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [dislocation density hardening](/hardening_microstructure/dislocation-density-hardening.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 214, 215, 216, 218
