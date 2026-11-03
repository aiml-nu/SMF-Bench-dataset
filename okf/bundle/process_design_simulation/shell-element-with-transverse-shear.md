---
type: Model
title: shell element with transverse shear
description: Mindlin-Reissner shell formulation that accounts for transverse shear, suitable for moderately thick shells, using MITC interpolation.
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

Mindlin-Reissner shell formulation that accounts for transverse shear, suitable for moderately thick shells, using MITC interpolation.

# Key facts

- The shell element is of Mindlin-Reissner type, so transverse shear deformation is included and the element can be used for relatively thick shells.[^R0077]
- For accurate shell results the structure must be thin-walled and faces should be modelled at the midplane; an offset is used when the mid-surface does not coincide with the geometry boundary.[^R0077]
- Plate analysis needs only three degrees of freedom (out-of-plane displacement and two normal rotations), while six degrees of freedom allow any analysis of an initially planar shell, requiring enough constraints to suppress in-plane rigid body motion.[^R0077]

# Equations

- $\mathbf{u} = \mathbf{u}_R + \zeta_0 \mathbf{a}$ — Midsurface displacement; u_R is the reference-surface displacement, zeta_0 the offset and a the rotational displacement of the shell normal.[^R0077]

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 588, 589, 590
