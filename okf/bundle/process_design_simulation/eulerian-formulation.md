---
type: Model
title: eulerian formulation
description: The Eulerian formulation describes material flow through a fixed spatial mesh, suited to steady-state and fluid-like forming processes.
tags:
- eulerian
- fixed mesh
- steady state
- fluid-like flow
- finite element
- sheet metal forming
aliases:
- Eulerian formulation
sources:
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Eulerian formulation describes the process with a fixed mesh in space, so that nodes stay fixed and material flows through them. It focuses on a fixed region in space and is best suited to fluid-mechanics-like problems. It avoids mesh degeneration but complicates the assignment of boundary conditions.[^R0322][^R0353]

# Key facts

### Suitability
- The Eulerian description is best suited for fluid mechanics problems because it focuses on a fixed region in space.[^R0322]
- Bulk forming processes and steady-state problems such as extrusion and rolling resemble fluid flow and are solved with an Eulerian FE approach.[^R0322]
- Transient rigid-plastic problems such as stretch forming and deep drawing have also been solved with the Eulerian flow approach, requiring the element mesh to be updated at each step.[^R0322]
- The Euler description with a fixed domain is convenient for stationary processes where the constitutive law has weak or negligible memory effects.[^R0552]
- It is used with the rigid-plastic flow approach, where the primary unknowns are nodal velocities.[^R0322]

### Advantages and limitations
- Nodes are fixed in space and material flows through the mesh, so there is no mesh degeneration, but assigning boundary conditions is complicated.[^R0353]
- Free surfaces are difficult to handle, and history variables are difficult to track.[^R0552]
- For steady state, a free surface is invariant: a material point on it stays on it until it reaches an obstacle, so free surface trajectories can be computed by integrating material point paths.[^R0552]

### Strain in steady flow
- Equivalent strain in steady Euler flow can be found from its material derivative along trajectories, grad(eps) dot v equals the equivalent strain rate.[^R0552]

### Combined methods
- Combined Lagrangian-Eulerian methods such as ALE and CEL merge advantages of both descriptions.[^R0353]

# Equations
- Steady-state equivalent strain rate as material derivative with velocity $v$: $\dot{\bar\varepsilon} = \frac{\partial\bar\varepsilon}{\partial t} + \mathrm{grad}(\bar\varepsilon)\cdot v = \mathrm{grad}(\bar\varepsilon)\cdot v$, where $\dot{\bar\varepsilon}$ is the equivalent strain rate, $\bar\varepsilon$ the equivalent strain, $t$ time, and $v$ the material velocity.[^R0552]

# Practical guidance
- Use the Eulerian approach for stationary or steady-state processes with weak memory effects, such as extrusion and rolling.[^R0552][^R0322]
- For transient processes such as stretch forming and deep drawing, the element mesh must be updated at each step.[^R0322]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [Lagrangian formulation](/process_design_simulation/lagrangian-formulation.md)
- [updated lagrangian formulation](/process_design_simulation/updated-lagrangian-formulation.md)
- [arbitrary lagrangian eulerian method](/process_design_simulation/arbitrary-lagrangian-eulerian-method.md)

[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 17, 29
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 12
[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 15, 16, 17, 18
