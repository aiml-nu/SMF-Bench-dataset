---
type: Property
title: beam cross section
description: Geometric section constants (area, inertia, torsion constant, shear factors) used by beam formulations, with built-in standard shapes.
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

Geometric section constants (area, inertia, torsion constant, shear factors) used by beam formulations, with built-in standard shapes.

# Key facts

- Built-in cross sections include rectangular, box, circular and pipe, with constants computed internally from dimensions.[^R0077]
- For circular and pipe sections a maximum bending stress is computed from the outer diameter since there are no extreme positions around the circumference.[^R0077]
- Maximum shear stress due to torsion is the torque divided by the torsional section modulus; this result is available only in 3D.[^R0077]
- The maximum von Mises stress is conservative because maxima of stress components generally occur at different positions over the section.[^R0077]

# Equations

- $\sigma_{mises} = \sqrt{\sigma_{max}^2 + 3\tau_{xy,max}^2 + 3\tau_{xz,max}^2}$ — Maximum von Mises effective stress for the section; sigma_max peak normal stress, tau shear stress maxima[^R0077]
- $\sigma_n = N/A$ — Normal stress from axial force N over cross-section area A, constant over the section[^R0077]

# Related concepts

- [beam](/process_design_simulation/beam.md)
- [torsion](/process_design_simulation/torsion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 704, 705, 706, 707, 708, 710, 711
