---
type: Equipment
title: truss element
description: Element that carries only axial force, used for trusses, cables, reinforcement bars and two-point springs or dampers.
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

Element that carries only axial force, used for trusses, cables, reinforcement bars and two-point springs or dampers.

# Key facts

- Truss elements can sustain only axial forces and have global displacements as degrees of freedom; they live on boundaries in 2D and edges in 3D.[^R0077]
- For cables that are not in tension, the analysis is numerically unstable, so an initial stress or weak springs must be added to start the solution.[^R0077]
- For a geometrically linear truss the element has stiffness only along its axis, so internal nodes on an edge make the model singular unless a straight edge constraint is applied.[^R0077]
- Truss cross section data is entered as the cross-section area A for the selected edges.[^R0077]

# Equations

- $\varepsilon_n=t\cdot\varepsilon_g\cdot t$ — Axial strain along the edge tangent t from the global strain tensor eps_g.[^R0077]
- $N=P_n A_0$ — Axial force N from the first Piola-Kirchhoff stress Pn and undeformed area A0.[^R0077]

# Related concepts

- [spring-damper](/process_design_simulation/spring-damper.md)
- [straight edge constraint](/process_design_simulation/straight-edge-constraint.md)
- [von mises effective stress](/process_design_simulation/von-mises-effective-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 790, 792, 794, 803, 804
