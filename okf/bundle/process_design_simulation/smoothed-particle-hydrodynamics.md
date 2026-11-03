---
type: Model
title: smoothed particle hydrodynamics
description: Mesh-free method using a cloud of nodes with a smoothing kernel; suited to large deformation, free surfaces and fracture.
tags: []
sources:
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mesh-free method using a cloud of nodes with a smoothing kernel; suited to large deformation, free surfaces and fracture.

# Key facts

- Mesh-free methods use nodes tied to material points and avoid mesh distortion, which is useful for large deformations and explosive forming.[^R0353]
- Mesh-free methods are often more expensive numerically than mesh-based methods, can be numerically unstable, and make essential boundary conditions harder to impose.[^R0353]

# Equations

- $\langle f(x_i)\rangle \approx \sum_{j=1}^{N} f(x_j)\,W_{ij}(x_i-x_j,h)\,V_j$ — Smoothed field approximation: f is the field variable, W_ij the kernel function, h the smoothing length, V_j the volume of particle j, N the number of neighbouring particles in the support domain.[^R0353]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 12, 13
