---
type: Property
title: gravity load
description: Body force from acceleration of gravity acting on mass, applied in a fixed spatial direction.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Body force from acceleration of gravity acting on mass, applied in a fixed spatial direction.

# Key facts

- The gravity load intensity is g = rho * g_vec, where rho is density and g_vec the gravity vector.[^R0077]
- The default gravity constant is 9.8066 m/s2, and default direction is negative y for 2D and negative z for 3D and axisymmetric models.[^R0077]

# Equations

- $\mathbf{g} = \rho \, \mathbf{g}_{vec}$ — Gravity load per volume; rho density, g_vec gravity acceleration vector[^R0077]

# Related concepts

- [body load](/process_design_simulation/body-load.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 526, 527
