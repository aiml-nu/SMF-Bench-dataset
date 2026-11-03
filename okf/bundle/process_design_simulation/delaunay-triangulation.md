---
type: Operation
title: delaunay triangulation
description: Triangulation method that inserts boundary nodes one at a time into a mesh so that circumscribing circles of triangles contain no other nodes; generalized to non-convex domains.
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

Triangulation method that inserts boundary nodes one at a time into a mesh so that circumscribing circles of triangles contain no other nodes; generalized to non-convex domains.

# Key facts

- The classical Delaunay method first builds an enclosing fictitious triangle, adds boundary nodes one by one by re-triangulating the cavity whose circumcircles contain the new node, and finally deletes triangles touching the fictitious triangle.[^R0577]
- For non-convex domains the classical Delaunay method yields an inconsistent mesh; a generalized version adds midpoints on boundary segments that are not triangle sides until a consistent mesh results.[^R0577]

# Related concepts

- [mesh generation](/process_design_simulation/mesh-generation.md)
- [mesh quality](/process_design_simulation/mesh-quality.md)
- [barycentric smoothing](/process_design_simulation/barycentric-smoothing.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3, 4
