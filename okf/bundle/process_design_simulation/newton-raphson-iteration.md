---
type: Operation
title: Newton-Raphson iteration
description: Newton-Raphson iteration is an iterative root-finding solver used to solve the nonlinear residual equations of the stress return mapping in elastic-plastic integration.
tags:
- newton-raphson
- stress return mapping
- implicit integration
- root finding
- elastoplasticity
- iterative solver
aliases:
- newton raphson iteration
sources:
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Newton-Raphson iteration is an iterative root-finding method used to solve the nonlinear residual equations arising in the stress return mapping. It serves as the solver for the elastic-plastic integration of the yield criterion when fully implicit Euler backward integration is applied. The residuals of the stress update are linearised and driven to zero iteratively.

# Key facts
- The stress return mapping is solved with an implicit backward Euler scheme, which is chosen for unconditional stability and allows larger time steps than explicit integration [^R0131]
- The stress update residuals for stress, plastic strain and yield function are linearised with a truncated Taylor series and solved iteratively by Newton-Raphson [^R0324]
- Newton-Raphson converges with order two when started close to the solution [^R0131]
- The iteration is stopped when the yield residual falls below a tolerance [^R0131]

# Equations
- Linearisation by truncated Taylor series of the residual vector $R(x)$ about the current iterate $x_k$: $R(x_{k+1}) \approx R(x_k) + J(x_k)\,\Delta x = 0$, where $J$ is the Jacobian of the residuals, $\Delta x = x_{k+1}-x_k$ is the Newton correction and $x$ collects stress, plastic strain and the plastic multiplier [^R0324]

# Practical guidance
- Stop the iteration when the yield residual falls below a tolerance [^R0131]
- Start the iteration close to the solution to obtain the order-two convergence [^R0131]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [return mapping](/process_design_simulation/return-mapping.md)
- [implicit stress update algorithm](/process_design_simulation/implicit-stress-update-algorithm.md)

[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 72, 73, 74
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 4
