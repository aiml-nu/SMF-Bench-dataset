---
type: Property
title: draw ratio
description: Ratio of blank diameter to punch diameter used to judge draw difficulty and the number of draw operations needed.
tags: []
sources:
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of blank diameter to punch diameter used to judge draw difficulty and the number of draw operations needed.

# Key facts

- The cost model computes the H/D ratio as the draw depth to diameter ratio and the T/D ratio as blank thickness to diameter, and it uses these to assign a T/D ratio class that sets the number of cylindrical draw hits.[^R0531]
- In the example, the draw area diameter is 120 mm and the final draw diameter is 60 mm, giving a reduction ratio of 0.5 for cylindrical draw.[^R0531]

# Equations

- $\text{Reduction ratio} = 1 - \frac{RD}{OD}$ — RD is the final (reduced) draw diameter and OD is the original draw area diameter; a larger reduction ratio means more severe drawing.[^R0531]

# Related concepts

- [stamping](/tooling_equipment/stamping.md)
- [stamping cost model](/economics_sustainability/stamping-cost-model.md)

[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 70, 72
