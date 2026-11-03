---
type: Property
title: shape index
description: Scalar measure of local surface shape computed from principal curvatures, ranging from -1 (concave) to 1 (convex).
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

Scalar measure of local surface shape computed from principal curvatures, ranging from -1 (concave) to 1 (convex).

# Key facts

- The shape index ranges between -1 and 1, where -1 indicates concave regions, 0 flat regions and 1 convex regions.[^R0519]
- The shape index is more informative than principal or Gaussian curvature alone for revealing sink marks or waviness.[^R0519]

# Equations

- $SI = \frac{1}{\pi}\arctan\left(\frac{2k_1k_2}{k_1^2+k_2^2}\right)$ — Shape index SI from principal curvatures k1 and k2 at a surface point[^R0519]

# Related concepts

- [principal curvature](/testing_characterisation/principal-curvature.md)
- [curvature analysis](/testing_characterisation/curvature-analysis.md)
- [sink mark](/quality_defects/sink-mark.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 4, 6
