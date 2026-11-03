---
type: Equipment
title: low-reflecting boundary condition
description: Boundary condition that lets elastic waves leave the domain without reflection in time-dependent analyses by matching impedance.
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

Boundary condition that lets elastic waves leave the domain without reflection in time-dependent analyses by matching impedance.

# Key facts

- By default the boundary takes material data from the adjacent domain to match impedance for pressure and shear waves; this works best when waves hit the boundary near normal incidence.[^R0077]
- A user can specify a diagonal mechanical impedance; by default it equals half the sum of density times pressure and shear wave speeds.[^R0077]
- In frequency domain a perfectly matched layer is usually a better option.[^R0077]

# Equations

- $d_i = \frac{\rho c_p + \rho c_s}{2} I$ — Default mechanical impedance; rho density, c_p pressure wave speed, c_s shear wave speed, I identity matrix.[^R0077]

# Related concepts

- [spring foundation](/process_design_simulation/spring-foundation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 386, 387, 388
