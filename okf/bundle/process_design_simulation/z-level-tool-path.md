---
type: Operation
title: z-level tool path
description: Contour tool path strategy obtained by cutting the part with equidistant horizontal planes spaced by a vertical increment.
tags: []
sources:
- id: R0267
  resource: /references/R0267.md
  title: Robot-based incremental sheet forming - the tool path planning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Contour tool path strategy obtained by cutting the part with equidistant horizontal planes spaced by a vertical increment.

# Key facts

- Z-level tool paths are obtained by cutting the part with equally spaced planes along the Z-axis; the vertical increment is the spacing between contours.[^R0267]
- Z-level paths give a less smooth surface finish than spiral paths because they lack a continuous vertical transition between contours.[^R0267]
- A truncated pyramid with a 30 degree wall angle was formed using a Z-level tool path in the robot simulation.[^R0267]

# Related concepts

- [tool path](/process_design_simulation/tool-path.md)
- [spiral tool path](/process_design_simulation/spiral-tool-path.md)
- [surface finish](/quality_defects/surface-finish.md)

[^R0267]: Robot-based incremental sheet forming - the tool path planning (2021), p. 4, 6
