---
type: Operation
title: arbitrary lagrangian eulerian method
description: A general mesh formulation in which the mesh moves with an arbitrary velocity, with Lagrangian and Euler descriptions as its limiting cases.
tags:
- ale
- mesh motion
- lagrangian
- eulerian
- wear simulation
- remeshing
aliases:
- arbitrary lagrange-euler method
sources:
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The arbitrary Lagrangian Eulerian (ALE) method is a general mesh formulation in which the mesh moves with an arbitrary velocity [^R0552]. It covers the Lagrangian and Euler descriptions as limiting cases [^R0552]. In commercial finite element codes it is commonly used together with a user mesh motion subroutine to handle wear-induced surface changes [^R0024].

# Key facts

### Mesh velocity
- The mesh velocity is arbitrary, with the exception that boundary nodes must move tangentially to the boundary, so the relative velocity normal to the boundary is zero [^R0552].
- The Lagrangian case corresponds to mesh velocity equal to material velocity [^R0552].
- The Euler case corresponds to zero mesh velocity [^R0552].

### Use in wear simulation
- Standard wear simulations in Abaqus are mostly based on the UMESHMOTION subroutine combined with the ALE technique [^R0024].
- This approach requires remeshing of the updated geometry, which is computationally expensive [^R0024].
- The paper's approach avoids this remeshing [^R0024].

# Equations
- Boundary condition for the ALE mesh velocity: $(v - v_M)\cdot n = 0$, where $v$ is the material velocity, $v_M$ is the mesh velocity, and $n$ is the boundary normal [^R0552].

# Related concepts

- [embedded roughness](/tribology/embedded-roughness.md)
- [archard wear law](/tribology/archard-wear-law.md)
- [eulerian formulation](/process_design_simulation/eulerian-formulation.md)
- [updated lagrangian formulation](/process_design_simulation/updated-lagrangian-formulation.md)

[^R0024]: A variational method to wear with embedded roughness (2025), p. 17, 18
[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 19
