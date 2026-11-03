---
type: Operation
title: latin hypercube sampling
description: Statistical design-of-experiments method producing a near-random, space-filling sample of parameter combinations.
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

Statistical design-of-experiments method producing a near-random, space-filling sample of parameter combinations.

# Key facts

- Latin hypercube sampling generates a near-random sample from a multidimensional parameter distribution; maximizing Euclidean distances between sample points covers the hypercube.[^R0265]
- The study used a 35 by 4 Latin hypercube sample (35 experiments over support angle, support force, infeed depth and wall angle), optimized within 1000 iterations.[^R0265]

# Related concepts

- [support force](/process_design_simulation/support-force.md)
- [support angle](/process_design_simulation/support-angle.md)
- [infeed depth](/process_design_simulation/infeed-depth.md)
- [wall angle](/formability_failure/wall-angle.md)

[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 4
