---
type: Operation
title: least squares smoothing
description: Global smoothing of finite element stresses or strains by least-squares minimisation, giving continuous fields for error estimation.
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

Global smoothing of finite element stresses or strains by least-squares minimisation, giving continuous fields for error estimation.

# Key facts

- Global least-squares smoothing gives a linear system with the same matrix for each stress component and is more accurate than purely local averaging.[^R0577]
- The Orkisz method smooths by fitting a second-order Taylor polynomial to neighbouring nodal displacements, giving derivatives at each node and a linear system of order 5 in 2D.[^R0577]

# Related concepts

- [a posteriori error estimation](/process_design_simulation/posteriori-error-estimation.md)
- [error indicator](/process_design_simulation/error-indicator.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 10, 11
