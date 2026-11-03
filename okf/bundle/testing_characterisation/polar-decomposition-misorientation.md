---
type: Test Method
title: polar decomposition misorientation
description: Crystal orientation change computed by polar decomposition of the elastic deformation gradient and calculating misorientation relative to the initial grain orientation, stored per integration point.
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

Crystal orientation change computed by polar decomposition of the elastic deformation gradient and calculating misorientation relative to the initial grain orientation, stored per integration point.

# Key facts

- The elastic part of the deformation gradient is polar decomposed to obtain a rotation tensor, and the misorientation with respect to the initial orientation is computed from that rotation; the result is stored only when the decomposition is non-singular.[^R0003]
- Misorientation is set to zero for martensite integration points in the code.[^R0003]

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 168, 182, 184
