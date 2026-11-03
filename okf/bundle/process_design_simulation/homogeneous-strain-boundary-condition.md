---
type: Operation
title: homogeneous strain boundary condition
description: Boundary condition prescribing the displacement on the RVE surface as a linear function of position using a constant strain tensor.
tags: []
sources:
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Boundary condition prescribing the displacement on the RVE surface as a linear function of position using a constant strain tensor.

# Key facts

- Homogeneous strain boundary conditions prescribe displacement u_i = E_ij x_j on the outer surface; they give higher stress levels than mixed or free-surface conditions in the 200-grain cube.[^R0007]

# Equations

- $u_i = E_{ij} x_j$ — Homogeneous strain boundary condition; E is constant macroscopic strain tensor, x the position vector.[^R0007]

# Related concepts

- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [surface effect](/hardening_microstructure/surface-effect.md)

[^R0007]: Some elements of microstructural mechanics (2003), p. 12, 16
