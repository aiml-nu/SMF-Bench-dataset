---
type: Operation
title: iterative linear solver
description: Iterative methods for large finite element linear systems, reducing CPU time and memory compared with direct methods and allowing parallel computing.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Iterative methods for large finite element linear systems, reducing CPU time and memory compared with direct methods and allowing parallel computing.

# Key facts

- For 3D problems with n degrees of freedom, a direct Crout solver with skyline storage needs CPU time growing as n^(7/3) and memory growing as n^(5/3), and is hard to parallelise.[^R0577]
- The minimum residual method is used for indefinite mixed-formulation systems where the conjugate gradient method cannot be applied directly, and it reduces memory and CPU time for large problems.[^R0577]

# Related concepts

- [multigrid method](/process_design_simulation/multigrid-method.md)
- [parallel computing](/process_design_simulation/parallel-computing.md)
- [penalty method](/process_design_simulation/penalty-method.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 20, 21, 22
