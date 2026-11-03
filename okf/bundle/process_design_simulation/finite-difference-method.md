---
type: Model
title: finite difference method
description: A numerical method that approximates derivatives by finite differences at nodal points, used for explicit time-stepping wave simulations.
tags:
- numerical-methods
- finite-difference
- courant-number
- wave-propagation
- stability
- simulation
aliases:
- finite-difference method
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0554
  resource: /references/R0554.md
  title: 'Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The finite difference method is a numerical approach that approximates derivatives by finite slopes and enforces the governing equation only at nodal points. Its accuracy depends on node spacing and on how boundary conditions are approximated [^R0554]. It is used with explicit time-stepping schemes to simulate ultrasonic wave propagation and stick-slip at a frictional boundary in one dimension [^R0025]. In the introductory example it is compared with the finite-element method [^R0554].

# Key facts

### Formulation
- Approximates derivatives by finite slopes and enforces the governing equation only at nodal points [^R0554].
- Accuracy depends on node spacing and on the approximation of boundary conditions [^R0554].

### Stability
- For stable numerical solutions, the Courant number c*dt/dx must be less than 1; the study used 0.702 [^R0025].

### Validation
- Numerical results agreed well with analytical solutions for the fundamental, third and fifth harmonics, particularly as xi approaches unity [^R0025].

# Equations
- $r=\frac{c\,\delta t}{\delta x}$, the Courant number, where $c$ is the wave speed, $\delta t$ the time step and $\delta x$ the spatial step; $r$ must be below 1 for stability [^R0025].

# Practical guidance
- Keep the Courant number c*dt/dx below 1 for stable solutions; the study used 0.702 [^R0025].
- Choose node spacing carefully, since accuracy depends on it, and approximate boundary conditions with care [^R0554].

# Related concepts

- [frictional interface stick-slip nonlinearity](/hardening_microstructure/frictional-interface-stick-slip-nonlinearity.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 59, 80, 87
[^R0554]: Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3, 4, 5, 7
