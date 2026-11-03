---
type: Operation
title: surface flattening
description: Unfolding a 3D sheet metal surface into a 2D flat pattern; developable faces are flattened analytically while non-developable faces need energy-based relaxation.
tags: []
sources:
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Unfolding a 3D sheet metal surface into a 2D flat pattern; developable faces are flattened analytically while non-developable faces need energy-based relaxation.

# Key facts

- A face is developable if it is linear along at least one direction (planes, cylinders, cones); non-developable faces require approximate flattening.[^R0544]
- Energy-based methods are the most common and effective way to flatten freeform surfaces; flattened non-developable faces are relaxed with springs to minimise deformation energy.[^R0544]
- Global deformation clusters are identified when faces surrounding the cluster form a cycle in the flatten tree or a node has non-unique flattening transformation; other clusters are local unless they exceed a relative dimensional threshold.[^R0544]

# Related concepts

- [sheet metal blank](/process_design_simulation/sheet-metal-blank.md)
- [feature recognition](/process_design_simulation/feature-recognition.md)

[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 3, 4, 5
