---
type: Operation
title: explicit formulation
description: Time integration in which the nodal acceleration is obtained directly from a diagonal (lumped) mass matrix without solving a global system; conditionally stable and widely used for dynamic or high-rate forming.
tags: []
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Time integration in which the nodal acceleration is obtained directly from a diagonal (lumped) mass matrix without solving a global system; conditionally stable and widely used for dynamic or high-rate forming.

# Key facts

- In explicit formulations the mass matrix is replaced by a diagonal (lumped) matrix so the acceleration vector follows by simple diagonal inversion, with no linear or nonlinear system to solve.[^R0552]
- Explicit schemes are conditionally stable: the time step must satisfy a Courant-type condition so elastic waves do not cross more than one element during an increment, giving steel time steps below about 1e-6 s.[^R0552]
- For forming processes lasting 0.1 to 10 s, explicit simulation would need an impractical number of increments, so tool velocities are artificially raised by a factor of 100 to 1000 or material density is increased, which can perturb the solution.[^R0552]
- Explicit schemes can exaggerate elastic oscillations unless numerical damping is added, and the two-level differentiation with smoothing can cause large errors for quasi-static processes where inertia is small.[^R0552]

# Equations

- $\Gamma_t = (DM_t)^{-1} R(X_t, V_t)$ — Nodal acceleration from the inverse of the diagonal lumped mass matrix DM and the residual force R[^R0552]
- $\Delta t < \frac{h}{\sqrt{E/\rho}}$ — Courant stability limit: time increment less than mesh size h divided by wave speed sqrt(E/rho), with E Young's modulus and rho density[^R0552]

# Related concepts

- [implicit formulation](/process_design_simulation/implicit-formulation.md)
- [lumping](/process_design_simulation/lumping.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6, 7
