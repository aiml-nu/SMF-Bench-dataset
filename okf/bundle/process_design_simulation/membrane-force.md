---
type: Property
title: membrane force
description: Internal plate force per unit length obtained by integrating in-plane stresses through the thickness.
tags: []
sources:
- id: R0121
  resource: /references/R0121.md
  title: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Internal plate force per unit length obtained by integrating in-plane stresses through the thickness.

# Key facts

- Under uniform stress through thickness, membrane forces are p_xx = sigma_xx h, p_yy = sigma_yy h and p_xy = sigma_xy h, where h is thickness.[^R0121]
- Membrane forces are obtained by integrating in-plane stresses through the thickness and are used by engineers in structural design.[^R0121]

# Equations

- $p_{xx}=\sigma_{xx}h,\; p_{yy}=\sigma_{yy}h,\; p_{xy}=\sigma_{xy}h$ — Membrane forces from stresses times thickness h[^R0121]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [traction boundary condition](/process_design_simulation/traction-boundary-condition.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 5, 6
