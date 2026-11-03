---
type: Practice
title: periodic boundary condition
description: Displacement constraints on RVE faces keeping opposite faces straight and equal, enabling constant triaxiality loading.
tags: []
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Displacement constraints on RVE faces keeping opposite faces straight and equal, enabling constant triaxiality loading.

# Key facts

- To hold stress triaxiality constant, the axial to transverse stress ratio must stay constant throughout deformation.[^R0017]
- Mesoscopic shear stress components are set to zero because nonzero values break unit cell surface symmetry and cause inhomogeneous deformation.[^R0017]
- Opposite RVE faces are kept straight and coupled to a control node M so that the prescribed node displacement is delivered to the surfaces.[^R0017]

# Equations

- $u_1(L,x_2,x_3) - u_1^M = 0$ — Right face displacement in x1 is coupled to control node M displacement u1^M, with L the unit cell edge length.[^R0017]

# Related concepts

- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 30, 31, 32
