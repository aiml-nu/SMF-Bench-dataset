---
type: Model
title: Lagrangian formulation
description: The Lagrangian formulation describes motion by following material particles, with mesh nodes moving with the material, which makes boundary conditions easy to apply but risks mesh distortion under large deformation.
tags:
- lagrangian
- finite element
- solid mechanics
- mesh distortion
- total lagrangian
- updated lagrangian
aliases:
- lagrangian formulation
sources:
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Lagrangian formulation describes motion attached to material particles, so the independent variables are the particle and time. Its mesh nodes follow material points. It is traditionally used in solid mechanics, and in finite element analysis its primary unknowns are displacements.

# Key facts
- The motion is written in terms of the particle's reference position X [^R0322].
- In a finite element context the primary variables are displacements, whereas the Eulerian formulation uses velocities [^R0322].
- Boundary nodes stay on the sample boundary and the deformation history is tracked, and boundary conditions are easy to apply [^R0353].

### Variants
- Total Lagrangian formulation: takes the initial stress-free configuration as reference [^R0322].
- Updated Lagrangian formulation: takes the last calculated configuration as reference [^R0322].

### Limitations
- Large deformation causes mesh distortion and degeneration [^R0353].
- Remeshing is often required, which is costly in extrusion, where remeshing may be needed every iteration [^R0353].

# Practical guidance
- Expect remeshing when large deformation distorts the mesh, and account for its cost in processes such as extrusion [^R0353].

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [eulerian formulation](/process_design_simulation/eulerian-formulation.md)
- [green strain tensor](/plasticity/green-strain-tensor.md)
- [remeshing](/process_design_simulation/remeshing.md)

[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 16, 17, 28
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 11
