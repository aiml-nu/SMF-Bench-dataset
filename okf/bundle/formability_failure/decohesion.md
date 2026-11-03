---
type: Defect
title: decohesion
description: Progressive separation of an adhesive bond governed by traction separation laws based on maximum stress and energy release rate, in mode I (tension) and mode II (shear).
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

Progressive separation of an adhesive bond governed by traction separation laws based on maximum stress and energy release rate, in mode I (tension) and mode II (shear).

# Key facts

- Decohesion is based on maximum stress and energy release rate; tearing in the normal direction is mode I and shear is mode II.[^R0077]
- The adhesive is linearly elastic up to the maximum stress; beyond it damage accumulates and stiffness is permanently reduced even on unloading.[^R0077]
- Three traction separation laws are available: linear, polynomial and multilinear, differing in the shape of the softening curve.[^R0077]
- In the linear separation law, compressive displacements are ignored and only tensile and tangential displacements contribute to mixed mode failure.[^R0077]

# Equations

- $u_i^0 = \sigma_{ic}/K_p \text{ (mode I)}, \quad u_{II}^0 = \sigma_{IIc}/K_\tau \text{ (mode II)}$ — Failure initiation displacements from maximum stresses and elastic stiffnesses.[^R0077]
- $u_{if} = \frac{2 G_{ic}}{\sigma_{ic}}$ — Decohesion displacement from energy release rate G_ic and maximum stress sigma_ic (linear law).[^R0077]
- $\frac{G_I}{G_{Ic}}^\eta + \frac{G_{II}}{G_{IIc}}^\eta = 1$ — Power law mixed mode failure criterion; eta mode mixity exponent.[^R0077]

# Related concepts

- [adhesion](/tribology/adhesion.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 398, 399, 400, 401, 402
