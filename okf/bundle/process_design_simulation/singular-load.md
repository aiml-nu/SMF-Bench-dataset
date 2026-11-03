---
type: Defect
title: singular load
description: Load applied to a point or line in a model, causing localized infinite-stress artifacts that depend on mesh size and material, and can hide real high-stress regions.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Load applied to a point or line in a model, causing localized infinite-stress artifacts that depend on mesh size and material, and can hide real high-stress regions.

# Key facts

- High stress around a point load dissipates within a few elements for both distributed and point loads in the example plate with a hole.[^R0077]
- High stress near a point load can mask the high stress region around a hole, so plot ranges may need to be set manually to compare.[^R0077]
- Default plot ranges are set from the extreme values of the plotted expression, so a singular load can dominate the visual scale.[^R0077]

# Related concepts

- [saint venant principle](/process_design_simulation/saint-venant-principle.md)
- [stress concentration](/formability_failure/stress-concentration.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 74
