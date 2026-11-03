---
type: Operation
title: multiphase element technique
description: Meshing method that superposes a regular 3D mesh on a microstructure image and assigns each integration point the property of the underlying voxel.
tags: []
sources:
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Meshing method that superposes a regular 3D mesh on a microstructure image and assigns each integration point the property of the underlying voxel.

# Key facts

- Its drawback is poor description of interfaces, since jumps at interfaces cannot be captured when an interface crosses an element.[^R0007]
- Mean stress and strain over the volume are identical to free meshing of Voronoi polyhedra, but local responses along a line can differ significantly unless the mesh is fine.[^R0007]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0007]: Some elements of microstructural mechanics (2003), p. 7
