---
type: Model
title: rigid domain
description: A rigid domain is an idealised body whose internal distances stay constant, described by translation and rotation degrees of freedom and needing only mass density as material input.
tags:
- rigid domain
- rigid body
- mass density
- degrees of freedom
- constraints
- equation of motion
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
A rigid domain is a material model for a body whose deformation is negligible, so its internal distances are constant. Its motion is described by translation and rotation degrees of freedom, and it is defined by its mass density and a center of rotation. Constraints, loads and springs can be attached to it at points. A body may be treated as rigid when its flexibility is negligible compared with other flexibilities in the system and stress in the body is not needed [^R0077].

# Key facts

### Material input
- A rigid domain has only one material property, the mass density, which is needed for dynamic analysis and mass forces [^R0077].
- If density is set to zero, the center of mass of the rigid domain is computed as if a uniform non-zero density had been given [^R0077].

### Degrees of freedom
- In 2D a rigid domain has two translations and one rotation about the z-axis [^R0077].
- In 3D it has six degrees of freedom, represented in COMSOL by three translations and a quaternion for rotation, giving seven parameters [^R0077].

### Center of rotation
- Default center of rotation options are center of mass, centroid of selected entities or user defined [^R0077].
- The center of rotation affects how displacements are interpreted [^R0077].

### Internal forces and constraints
- The only internal force of a rigid domain is the inertial force, so only mass density is required to define it [^R0077].
- A fixed constraint and a prescribed displacement/rotation cannot be combined on the same rigid domain [^R0077].

# Equations
- Translational equation of motion: $F=m\,\ddot{u}$, where $F$ is the force, $m$ the mass, and $\ddot{u}$ the acceleration of the center of mass [^R0077].
- Rotational equation of motion: $M=I\,\ddot{\Theta}$, where $M$ is the moment, $I$ the moment of inertia tensor, and $\ddot{\Theta}$ the angular acceleration [^R0077].

# Practical guidance
- Use a rigid domain only when body flexibility is negligible compared with other flexibilities in the system and stress in the body is not needed [^R0077].
- Avoid combining a fixed constraint with a prescribed displacement or rotation on the same rigid domain [^R0077].

# Related concepts

- [prescribed displacement](/process_design_simulation/prescribed-displacement.md)
- [fixed constraint](/process_design_simulation/fixed-constraint.md)
- [spring foundation](/process_design_simulation/spring-foundation.md)
- [rigid body rotation](/process_design_simulation/rigid-body-rotation.md)
- [moment of inertia](/springback_residual/moment-of-inertia.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 349, 350, 352, 495, 496, 497, 499, 500
