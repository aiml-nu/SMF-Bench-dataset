---
type: Model
title: graph neural network
description: Neural network operating on graph-structured data by aggregating node features over neighbourhoods; GAT and Chebconv variants were tested for area of interest detection.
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

Neural network operating on graph-structured data by aggregating node features over neighbourhoods; GAT and Chebconv variants were tested for area of interest detection.

# Key facts

- Class imbalance, with too few positive nodes, is the main challenge for GNN classifiers on the defect dataset.[^R0519]
- A learning rate of 1e-5, weight decay of 5e-6 and dropout 0.50 were used, with batch size 40,000 nodes for the GNN.[^R0519]

# Related concepts

- [contour tree](/process_design_simulation/contour-tree.md)
- [area of interest](/quality_defects/area-of-interest.md)
- [class imbalance](/process_design_simulation/class-imbalance.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 7, 14
