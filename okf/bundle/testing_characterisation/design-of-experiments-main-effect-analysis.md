---
type: Operation
title: design of experiments main effect analysis
description: Two-level factorial experimental plan where main effects are averaged over the other factors; used to rank parameter influence on edge strain, bow and springback.
tags: []
sources:
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Two-level factorial experimental plan where main effects are averaged over the other factors; used to rank parameter influence on edge strain, bow and springback.

# Key facts

- Four two-level factors (flange length, forming angle, inter-station distance, thickness) gave 16 combinations, each tested for each material; main effects were computed for each thickness separately, with N = 8 experiments per level.[^R0513]

# Equations

- $\text{Main effect}(FA^{+}) = \frac{\sum PLES(FA^{+})}{N/2}$ — Mean peak longitudinal edge strain at the high forming angle level, where N/2 = 4 is the number of runs at that level per thickness; similar for the low level.[^R0513]

# Related concepts

- [longitudinal edge strain](/formability_failure/longitudinal-edge-strain.md)
- [longitudinal bow](/quality_defects/longitudinal-bow.md)
- [springback](/springback_residual/springback.md)

[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 4, 5
