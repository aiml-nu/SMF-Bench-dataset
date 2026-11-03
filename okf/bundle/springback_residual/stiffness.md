---
type: Property
title: stiffness
description: Resistance to elastic deformation, defined as force divided by displacement; for three-point bending it increases with moment of inertia.
tags: []
sources:
- id: R0404
  resource: /references/R0404.md
  title: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Resistance to elastic deformation, defined as force divided by displacement; for three-point bending it increases with moment of inertia.

# Key facts

- For a simply supported three-point bend, stiffness k = 48 E I / l^3, so stiffness increases linearly with moment of inertia.[^R0404]

# Equations

- $k=\frac{P}{\delta}=\frac{48EI}{l^{3}}$ — k stiffness (N/mm), P load (N), delta deflection (mm), E elastic modulus (MPa), I moment of inertia (mm^4), l span length (mm)[^R0404]
- $\delta=\frac{P l^{3}}{48 E I}$ — Mid-span deflection under central load P for three-point bending of span l[^R0404]

# Related concepts

- [moment of inertia](/springback_residual/moment-of-inertia.md)
- [three-point bending test](/testing_characterisation/three-point-bending-test.md)
- [dome structure](/process_design_simulation/dome-structure.md)

[^R0404]: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli) (2017), p. 8
