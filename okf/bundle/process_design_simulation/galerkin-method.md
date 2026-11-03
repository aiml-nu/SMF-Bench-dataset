---
type: Model
title: galerkin method
description: Weighted-residual finite element approach in which the weak form of the governing equations is tested with the same shape functions as the unknown, applicable to nonlinear and non-variational problems.
tags: []
sources:
- id: R0553
  resource: /references/R0553.md
  title: 'Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Weighted-residual finite element approach in which the weak form of the governing equations is tested with the same shape functions as the unknown, applicable to nonlinear and non-variational problems.

# Key facts

- The Galerkin method can be applied to virtually any problem, including cases where conductivity depends on temperature and no variational functional exists.[^R0553]
- For temperature-independent conductivity, the Galerkin equations are identical to those from minimizing the discretized variational functional.[^R0553]
- In mechanics, the Galerkin method corresponds to discretizing the virtual work principle, with the virtual velocity field using the same shape functions as the displacement.[^R0553]

# Related concepts

- [isoparametric element](/process_design_simulation/isoparametric-element.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 20, 21
