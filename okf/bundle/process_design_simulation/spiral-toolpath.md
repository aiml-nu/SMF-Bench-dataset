---
type: Operation
title: spiral toolpath
description: A spiral toolpath descends continuously over the part contour, removing step-down marks but usually requiring custom code rather than standard CAM.
tags: []
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A spiral toolpath descends continuously over the part contour, removing step-down marks but usually requiring custom code rather than standard CAM.

# Key facts

- Spiral toolpaths give continuous incremental descent and leave no marks at step down.[^R0492]
- Most CAM programs do not generate spiral trajectories, so one study built the path in a spreadsheet and linked points by linear interpolation.[^R0492]

# Related concepts

- [toolpath generation](/process_design_simulation/toolpath-generation.md)
- [surface roughness in incremental forming](/quality_defects/surface-roughness-in-incremental-forming.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 14, 16
