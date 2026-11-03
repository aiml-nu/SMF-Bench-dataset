---
type: Model
title: airy stress function
description: Scalar potential that automatically satisfies the plane equilibrium equations and reduces the plane elasticity problem to one biharmonic equation.
tags: []
sources:
- id: R0119
  resource: /references/R0119.md
  title: Two-Dimensional Formulation (plane strain/plane stress)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Scalar potential that automatically satisfies the plane equilibrium equations and reduces the plane elasticity problem to one biharmonic equation.

# Key facts

- The Airy stress function method reduces the general plane elasticity formulation to a single governing equation in one unknown, which is solvable by standard applied mathematics methods.[^R0119]
- Stresses are obtained as second derivatives of the Airy function, which automatically satisfy equilibrium for conservative body forces.[^R0119]
- The governing biharmonic equation for the Airy function is identical for plane strain and plane stress and is independent of elastic constants when only traction boundary conditions are specified for a simply connected region.[^R0119]
- For harmonic body force potentials such as gravity the biharmonic equation is homogeneous.[^R0119]

# Equations

- $\nabla^4 \phi = 0$ — Biharmonic equation for the Airy stress function phi with homogeneous (harmonic-potential) body forces; nabla is the Laplacian.[^R0119]
- $\sigma_x = \partial^2\phi/\partial y^2 + V, \quad \sigma_y = \partial^2\phi/\partial x^2 + V, \quad \tau_{xy} = -\partial^2\phi/\partial x\partial y$ — Stress components from the Airy function phi for conservative body force potential V; sigma_x, sigma_y are normal stresses and tau_xy is shear stress.[^R0119]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [conservative body force](/process_design_simulation/conservative-body-force.md)

[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 22, 26, 27
