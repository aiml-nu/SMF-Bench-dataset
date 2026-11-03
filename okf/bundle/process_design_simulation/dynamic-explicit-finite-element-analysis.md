---
type: Model
title: dynamic explicit finite element analysis
description: Explicit time integration using lumped diagonal mass matrices and element-by-element computation, widely used for quasi-static sheet forming.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Explicit time integration using lumped diagonal mass matrices and element-by-element computation, widely used for quasi-static sheet forming.

# Key facts

- Dynamic explicit methods compute nodal acceleration from Newton's law with a diagonal lumped-mass matrix, allowing node-by-node solution without assembling or solving global equations.[^R0578]
- Very small time steps are required so that geometric and material nonlinearities do not corrupt the step-by-step solution.[^R0578]
- Dynamic explicit solution time grows more slowly with degrees of freedom than static solution time, so it can be more efficient for large problems, although its accuracy is generally not known.[^R0578]
- Contact in dynamic explicit codes is usually enforced with a penalty approach that applies fictitious forces to penetrating nodes; the details strongly affect stability and accuracy.[^R0578]

# Related concepts

- [penalty method](/process_design_simulation/penalty-method.md)
- [static implicit finite element analysis](/process_design_simulation/static-implicit-finite-element-analysis.md)
- [mass scaling](/process_design_simulation/mass-scaling.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3, 4
