---
type: Practice
title: solid-shell connection
description: A coupling that joins a shell to a solid, either at a shell edge or as cladding on a solid boundary, with rigid or flexible (softened) constraint options.
tags:
- shell
- solid
- coupling
- connection
- multiphysics
- constraints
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
A solid-shell connection couples a shell to a solid domain in 3D, either as a transition from a shell edge to a solid boundary or as a shell placed on a solid boundary as cladding. The notes state that shell theory is assumed valid on both sides of the connection. It is implemented as a multiphysics connection node that joins solid-element domains to shell edges or boundaries.

# Key facts

### Geometry and matching
- The solid thickness in the shell normal direction must match the shell thickness, and the shell midsurface is placed at the solid midsurface [^R0077]
- The default connection search distance is half the shell thickness, and the connection tolerance defaults to 0.5% of the shell thickness [^R0077]

### Connection types
- The rigid version adds constraints only at the solid boundary and can cause local disturbances of the stress field because thickness cannot change [^R0077]
- The simplified connection only adds constraints to the solid boundary and generally causes local disturbances in the stress field [^R0077]
- The flexible (softened) version adds three extra degrees of freedom per selected point, or along the shell edge, giving a more accurate transition [^R0077]
- The flexible version can become underconstrained if the solid mesh is very coarse [^R0077]

### Limitations
- Enforcing the simple transverse constraint imposes a plane strain condition in the solid that is inconsistent with shell theory and gives unphysical local stresses when Poisson's ratio is nonzero; the effect decays within a few elements [^R0077]

### Versions
- The Solid Connection node is obsolete and superseded by the Solid-Shell Connection multiphysics coupling in version 5.3 and later [^R0077]

# Practical guidance
- Use the flexible connection for a more accurate transition, but check that the solid mesh is not too coarse to avoid underconstraint [^R0077]
- Expect local stress disturbances near the connection with rigid or simplified options, and keep the solid mesh refined so that the plane strain effect decays within a few elements [^R0077]

# Related concepts

- [mitc shell formulation](/process_design_simulation/mitc-shell-formulation.md)
- [plane stress assumption](/process_design_simulation/plane-stress-assumption.md)
- [rigid connector](/process_design_simulation/rigid-connector.md)
- [mesh](/process_design_simulation/mesh.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 603, 604, 658, 858, 859
