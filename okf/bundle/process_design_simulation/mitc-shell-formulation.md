---
type: Model
title: mitc shell formulation
description: MITC shell element approach that interpolates strain components separately at tying points to avoid locking, usable for thin (Kirchhoff) and thick (Mindlin) shells.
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

MITC shell element approach that interpolates strain components separately at tying points to avoid locking, usable for thin (Kirchhoff) and thick (Mindlin) shells.

# Key facts

- MITC interpolation functions and tying points are specific to each element shape and order, and transverse shear strain energy uses a correction factor of 5/6.[^R0077]
- Where two shells meet at an angle, each element keeps its own normal; an automatic fold-line search treats an edge as a fold line when the normal angle exceeds a default of 0.05 rad (about 3 degrees).[^R0077]
- The MITC interpolation is normally kept active; the Shell interface can be geometrically nonlinear and is used for thin and thick shells.[^R0077]

# Equations

- $n_j \cdot n_k = (n_j + a_j)\cdot(n_k + a_k)$ — Fold-line constraint keeping the angle between normals of adjacent shell boundaries constant (linearized form without nonlinear terms in geometrically linear analysis); n_j, n_k are undeformed normals and a_j, a_k normal displacements.[^R0077]

# Related concepts

- [shell midsurface kinematics](/process_design_simulation/shell-midsurface-kinematics.md)
- [shell offset](/process_design_simulation/shell-offset.md)
- [plane stress assumption](/process_design_simulation/plane-stress-assumption.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 594, 613, 615, 616
