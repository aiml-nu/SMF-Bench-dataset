---
type: Operation
title: mesh
description: Subdivision of a domain into nonoverlapping elements connected at global nodes, with a connection table linking local and global numbering.
tags: []
sources:
- id: R0554
  resource: /references/R0554.md
  title: 'Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Subdivision of a domain into nonoverlapping elements connected at global nodes, with a connection table linking local and global numbering.

# Key facts

- The connection table (element node array) maps local node numbers in each element to global node numbers, and for internal nodes two connected elements can be identified from it.[^R0554]
- A consistent two-dimensional triangulation must have no overlapping triangles and no artificial holes; triangle nodes should be numbered counterclockwise for a positive area.[^R0554]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [shape function](/process_design_simulation/shape-function.md)
- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)

[^R0554]: Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 9, 10, 21
