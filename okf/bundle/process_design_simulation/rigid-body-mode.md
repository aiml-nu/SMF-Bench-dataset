---
type: Phenomenon
title: rigid body mode
description: Rigid body modes are zero-stiffness, deformation-free motions of an unconstrained structure that make stationary models unsolvable unless suppressed by constraints.
tags:
- rigid body mode
- structural mechanics
- constraints
- eigenfrequency
- stiffness matrix
- solvability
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
Rigid body modes are motions of an unconstrained structure without any deformation, corresponding to zero stiffness. In a stationary structural analysis they make the model unsolvable, so they must be suppressed by constraints. Their number is set by the model type and dimension, and in dynamic analysis such motion is admissible.

# Key facts

### Solvability and constraints
- A stationary structural problem is solvable only if the structure is sufficiently constrained so that no rigid body modes or stress-free deformation states exist. [^R0077]
- Underconstraint shows up as a singular or ill-conditioned stiffness matrix, nonconvergence of nonlinear or iterative solvers, or extremely large displacements. [^R0077]
- In a dynamic analysis rigid body motion is admissible because inertial forces balance the external forces. [^R0077]

### Number of rigid body modes by model type
- A 3D body has 6 rigid body modes (3 translations and 3 rotations). [^R0077] [^R0077]
- A 2D axisymmetric model has 1 rigid body mode (z translation). [^R0077] [^R0077]
- A 2D solid, beam or truss model has 3 rigid body modes (2 translations and 1 rotation). [^R0077] [^R0077]
- A 2D plate model has 3 rigid body modes (1 translation and 2 rotations). [^R0077] [^R0077]

### Detection in eigenfrequency analysis
- An eigenfrequency analysis can reveal rigid body modes as modes with zero eigenfrequency. [^R0077]
- In practice, rigid body eigenfrequencies are not computed as exactly zero but may appear as small numbers that can be negative or complex. [^R0077]

# Practical guidance
- When running an eigenfrequency analysis, use a nonzero search value near the order of the first important nonzero eigenfrequency so that rigid body eigenfrequencies are separated from the physical ones. [^R0077]

# Related concepts

- [eigenfrequency analysis](/process_design_simulation/eigenfrequency-analysis.md)
- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [stationary analysis](/process_design_simulation/stationary-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 38, 39, 78, 79
