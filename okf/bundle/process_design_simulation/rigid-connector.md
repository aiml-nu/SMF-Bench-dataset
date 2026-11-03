---
type: Equipment
title: rigid connector
description: A kinematic constraint that forces selected boundaries or edges to move as one rigid body about a common reference point, optionally with finite rotations.
tags:
- boundary condition
- rigid body
- kinematics
- constraint
- moment load
- center of rotation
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
A rigid connector is a constraint applied to one or more boundaries or edges that forces them to behave as connected to a common rigid body. It moves all selected boundaries as a single rigid object, whether or not they are geometrically adjacent. Prescribed displacements, rotations, and moments can be applied through a single reference point. [^R0077]

# Key facts

### Role and loading
- A rigid connector is applied to one or more boundaries or edges and forces them to behave as connected to a common rigid body. [^R0077]
- Moment loads in the Solid Mechanics interface are applied by attaching a rigid connector, because solid elements have no rotational degrees of freedom. [^R0077]

### Kinematics
- All selected boundaries move as a single rigid body whether or not they are geometrically adjacent. [^R0077]
- The selected edges move as one rigid object regardless of whether they are geometrically adjacent. [^R0077]
- In geometrically nonlinear studies the rigid connector accounts for finite rotations. [^R0077]

### Center of rotation
- The center of rotation defaults to the geometric center of the selection and is where prescribed displacements are applied. [^R0077]
- The center of rotation also defines where results are interpreted. Automatic placement uses the geometric center of the selected edges. [^R0077]

# Equations
- $X_C = X_{C,input} + X_{offset}$, where $X_C$ is the center of rotation position, $X_{C,input}$ is the position given by the chosen input method, and $X_{offset}$ is an optional offset vector. [^R0077]

# Practical guidance
- Attach a rigid connector to apply moment loads to solid models, since solid elements lack rotational degrees of freedom. [^R0077]

# Related concepts

- [prescribed displacement](/process_design_simulation/prescribed-displacement.md)
- [center of rotation](/process_design_simulation/center-of-rotation.md)
- [thermal expansion constraint](/process_design_simulation/thermal-expansion-constraint.md)
- [thermal expansion](/rate_temperature/thermal-expansion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 75, 84, 549, 550, 551, 661, 662, 663
