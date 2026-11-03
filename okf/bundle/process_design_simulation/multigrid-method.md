---
type: Operation
title: multigrid method
description: Multigrid is a numerical solver acceleration technique that smooths on fine grids and corrects on coarse grids, with convergence depending on stable coarsening for difficult elliptic problems.
tags:
- multigrid
- iterative solver
- elliptic pde
- coarse grid correction
- two-grid method
- numerical acceleration
sources:
- id: R0018
  resource: /references/R0018.md
  title: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Multigrid is a numerical solver acceleration technique for large elliptic boundary-value problems. It accelerates iterative convergence by smoothing the solution or residual on fine grids and applying corrections computed on coarse grids. A two-grid variant of this idea has been used to accelerate viscoplastic flow computations.

# Key facts

### Convergence and conditioning
- The standard multigrid approach is ill-conditioned for elliptic boundary-value problems with stochastic coefficients, where fractal patterns can emerge. [^R0018]
- For such problems, stable intermediate coarsening steps are especially necessary. [^R0018]
- Ideas on fluctuations in stochastic homogenization may help in constructing suitable multigrid algorithms for these problems. [^R0018]

### Two-grid method
- A two-grid method smooths the residual on the fine mesh, restricts it to the coarse mesh, solves for a coarse correction, and then interpolates the correction back. This is repeated until the residual norm meets a tolerance. [^R0577]
- On practical viscoplastic examples, the two-grid method gives acceleration factors of 2 to 5. [^R0577]

# Practical guidance
- For elliptic problems with stochastic coefficients, use stable intermediate coarsening steps, since the standard approach may be ill-conditioned. [^R0018]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [iterative linear solver](/process_design_simulation/iterative-linear-solver.md)
- [parallel computing](/process_design_simulation/parallel-computing.md)

[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 11
[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 23, 24, 25
