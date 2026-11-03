---
type: Operation
title: implicit formulation
description: Time integration in which velocities are found by solving a global linear or nonlinear equilibrium system each increment; inertia is usually neglected in metal forming because it contributes under 1% of the energy.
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

Time integration in which velocities are found by solving a global linear or nonlinear equilibrium system each increment; inertia is usually neglected in metal forming because it contributes under 1% of the energy.

# Key facts

- In most metal-forming processes inertia forces contribute less than 1% of the energy variation, so the equilibrium equation reduces to R(V,X)=0 solved for the velocity at each time step.[^R0552]
- In the simple implicit scheme the velocity is solved at the start of the increment and positions are updated by an Euler step; the more implicit variant uses the end-of-increment velocity and is generally more complicated but more stable.[^R0552]
- Implicit integration is preferred when numerical instability can occur, and for convex yield criteria the implicit return gives a unique solution.[^R0552]

# Equations

- $R(V^t, X^t) = 0$ — Quasi-static equilibrium residual solved for global velocity V at time t with coordinates X[^R0552]
- $X^{t+\Delta t} = X^t + \Delta t\, V^{t+\Delta t}$ — End-of-increment implicit Euler update of nodal positions[^R0552]

# Related concepts

- [explicit formulation](/process_design_simulation/explicit-formulation.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5, 11, 25
