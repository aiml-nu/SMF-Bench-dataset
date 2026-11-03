---
type: Defect
title: geometric deviation
description: Difference between the formed part geometry and the desired geometry, measured by digitizing formed parts and used as the target to minimize.
tags: []
sources:
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Difference between the formed part geometry and the desired geometry, measured by digitizing formed parts and used as the target to minimize.

# Key facts

- Geometric deviation at each toolpath point is extracted from digitized scans of formed parts and used as the response value in machine learning models.[^R0265]
- Infeed depths above 0.6 mm produce very high geometric deviations in the study.[^R0265]

# Related concepts

- [infeed depth](/process_design_simulation/infeed-depth.md)
- [support force](/process_design_simulation/support-force.md)
- [support angle](/process_design_simulation/support-angle.md)
- [wall angle](/formability_failure/wall-angle.md)

[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 1, 3, 5
