---
type: Model
title: graph representation of microstructure
description: Representation of a polycrystal as an undirected weighted connectivity graph where grains are nodes and contacts are edges, used for learning elastic and energy responses.
tags: []
sources:
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Representation of a polycrystal as an undirected weighted connectivity graph where grains are nodes and contacts are edges, used for learning elastic and energy responses.

# Key facts

- In the graph representation each crystal is a node and two crystals in contact are connected by an edge, with node features such as orientation, grain size, volume and number of neighbours.[^R0016]
- Graph convolution with a symmetric normalised graph Laplacian was used to learn polycrystal elasticity on unseen RVEs.[^R0016]

# Related concepts

- [polycrystal plasticity](/plasticity/polycrystal-plasticity.md)
- [graph convolution](/process_design_simulation/graph-convolution.md)

[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 17, 20
