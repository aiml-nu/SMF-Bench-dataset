---
type: Practice
title: mesh element type for topology optimization
description: Choice between hexahedron and tetrahedron solid elements for topology optimization, weighing solution similarity against processing time and setup effort.
tags: []
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Choice between hexahedron and tetrahedron solid elements for topology optimization, weighing solution similarity against processing time and setup effort.

# Key facts

- On a small test model, hexahedron and tetrahedron meshes gave similar topology results, but processing took about 2.5 hours with tetrahedrons versus 8 hours with hexahedrons.[^R0147]
- Hexahedron meshes are more time-consuming to set up than tetrahedron meshes, so tetrahedron elements were chosen.[^R0147]
- Refining the element size in the topology optimization mesh gave a very time-consuming calculation and a nonsense structure, so mesh dependency was not resolved.[^R0147]

# Related concepts

- [topology optimization](/process_design_simulation/topology-optimization.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 55, 56, 59
