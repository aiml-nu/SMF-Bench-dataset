---
type: Property
title: von mises effective stress
description: Scalar equivalent stress combining axial, bending, shear and torsional stress components, used to check yielding in beam cross sections.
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

Scalar equivalent stress combining axial, bending, shear and torsional stress components, used to check yielding in beam cross sections.

# Key facts

- In the beam cross section interface the von Mises effective stress is computed from the axial, bending, bending shear and torsional shear stress components.[^R0077]
- The Safety node in the beam cross section interface can evaluate failure using von Mises, Tresca, Rankine or user-defined criteria, giving a failure index, damage index, safety factor and margin of safety.[^R0077]
- In the safety node, the safety factor is 1/FI for a linear criterion, safe when SF is greater than 1, and margin of safety is SF minus 1.[^R0077]

# Equations

- $\sigma_{vM}=\sqrt{(\sigma_N+\sigma_{M1}+\sigma_{M2})^2+3(\tau_{T1x}+\tau_{T2x}+\tau_{Mtx})^2+3(\tau_{T1y}+\tau_{T2y}+\tau_{Mty})^2}$ — von Mises effective stress from axial, bending and shear stress components.[^R0077]

# Related concepts

- [torsion](/process_design_simulation/torsion.md)
- [beam cross section properties](/process_design_simulation/beam-cross-section-properties.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 784, 787
