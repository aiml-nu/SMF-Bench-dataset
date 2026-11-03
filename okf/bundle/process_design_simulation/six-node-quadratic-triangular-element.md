---
type: Equipment
title: six-node quadratic triangular element
description: Curved isoparametric triangle with midside nodes and second-order shape functions, integrated with special triangle quadrature rules.
tags: []
sources:
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Curved isoparametric triangle with midside nodes and second-order shape functions, integrated with special triangle quadrature rules.

# Key facts

- The six-node triangle shape functions are second-order polynomials in triangular coordinates, with corner functions p(2p-1) and midside functions 4pq, 4qr, 4pr.[^R0582]
- A six-point triangle integration rule integrates a polynomial of degree 3 exactly, while a three-point rule integrates degree 1 exactly.[^R0582]

# Equations

- $N_1^0=p(2p-1),\quad N_4^0=4pq$ — Corner and midside shape functions of the six-node triangle in triangular coordinates.[^R0582]

# Related concepts

- [numerical integration in triangles](/process_design_simulation/numerical-integration-in-triangles.md)
- [isoparametric element](/process_design_simulation/isoparametric-element.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 4, 6
