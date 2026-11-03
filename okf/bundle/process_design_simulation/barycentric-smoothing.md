---
type: Operation
title: barycentric smoothing
description: Iterative node relocation to the average of connected neighbours, optionally weighted by element quality, to produce more regular elements.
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

Iterative node relocation to the average of connected neighbours, optionally weighted by element quality, to produce more regular elements.

# Key facts

- Basic barycentric smoothing moves each interior node to the average position of its connected neighbour nodes and repeats until positions stop changing, usually in few iterations.[^R0577]
- Efficient barycentric smoothing weights element centroids by 1/(1+q_e), giving more influence to poor-quality distorted elements.[^R0577]

# Equations

- $X'_i = \frac{1}{c(i)}\sum_{j\in C(i)} X_j$ — new position of node i as average of its c(i) connected neighbour nodes C(i)[^R0577]
- $w_e = 1/(1+q_e)$ — weight of element e, larger for poorer quality elements[^R0577]

# Related concepts

- [mesh quality](/process_design_simulation/mesh-quality.md)
- [delaunay triangulation](/process_design_simulation/delaunay-triangulation.md)
- [exchange of diagonal](/process_design_simulation/exchange-of-diagonal.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5, 6
