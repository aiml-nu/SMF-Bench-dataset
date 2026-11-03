---
type: Property
title: shear correction factor
description: Multiplier that makes the average-shear strain energy equal to the true shear energy of a cross section, defining an effective shear area for shear-flexible beams.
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

Multiplier that makes the average-shear strain energy equal to the true shear energy of a cross section, defining an effective shear area for shear-flexible beams.

# Key facts

- The shear area is the reduced area that replaces the true area when computing shear deformation of a beam; it is the true area times the shear correction factor.[^R0077]
- The shear correction factor is obtained by equating the true strain energy from the actual shear stress distribution with the energy from the average shear stress acting over the shear area.[^R0077]

# Equations

- $A_s=\kappa A$ — Shear area As equals shear correction factor kappa times true cross-section area A.[^R0077]
- $\kappa_1=\left(\int_A \tau_1(\mathbf{x})^2\,dA\right)^{-1}$ — Shear correction factor for shear force in the x1 direction, with tau_1 the shear stress from a unit force in x1.[^R0077]

# Related concepts

- [beam cross section properties](/process_design_simulation/beam-cross-section-properties.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 771, 772
