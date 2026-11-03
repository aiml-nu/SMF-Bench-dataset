---
type: Operation
title: fixed span method
description: Curvature estimation by fitting a circle over a constant number of points; short spans amplify noise and long spans miss small shapes.
tags: []
sources:
- id: R0512
  resource: /references/R0512.md
  title: A robust prediction method of surface deflection using stoning simulation and curvature analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Curvature estimation by fitting a circle over a constant number of points; short spans amplify noise and long spans miss small shapes.

# Key facts

- A too-short fixed span leaves noise unremoved so small shapes are indistinguishable from noise; a too-long span increases fitting error and can miss small shapes.[^R0512]
- With noisy data (0.5 mm) a fixed span of 3 mm gave very different curvature, while about seven or more points were needed to reduce noise effects.[^R0512]
- The optimal fixed span depends on shape and data source, so it is not suitable for automation.[^R0512]

# Related concepts

- [curvature analysis](/testing_characterisation/curvature-analysis.md)
- [adaptive span method](/testing_characterisation/adaptive-span-method.md)
- [circle fitting](/testing_characterisation/circle-fitting.md)

[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 3, 5
