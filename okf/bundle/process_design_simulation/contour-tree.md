---
type: Model
title: contour tree
description: Topological graph of a scalar field on a mesh that captures how isocontours merge and split, used to segment FE results.
tags: []
sources:
- id: R0519
  resource: /references/R0519.md
  title: Area of interest algorithm for surface deflection areas
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Topological graph of a scalar field on a mesh that captures how isocontours merge and split, used to segment FE results.

# Key facts

- Contour trees are a special form of Reeb graph that captures the topology of isocontours of a scalar field defined on a mesh.[^R0519]
- Contour trees consist of extrema nodes and join/saddle nodes; extrema are critical points of the scalar field.[^R0519]
- Contour tree preprocessing gives poor results when the simulation data contains noise.[^R0519]

# Related concepts

- [graph neural network](/process_design_simulation/graph-neural-network.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 4
