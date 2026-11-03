---
type: Property
title: drawing ratio
description: Drawing ratio is the blank diameter divided by the punch diameter, a measure of deep-drawing severity that must stay at or below 2 for a successful cylindrical draw.
tags:
- deep drawing
- drawing ratio
- blank holder force
- formability
- sheet metal
sources:
- id: R0383
  resource: /references/R0383.md
  title: Effect of Various Parameters on the Wrinkling In Deep Drawing Cylindrical Cups
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The drawing ratio is a measure of deep-drawing severity defined as the blank diameter divided by the punch diameter. It relates the blank size to the cup size. In the notes it is also used to correlate optimal blank holder force (BHF) schedules.

# Key facts
- Defined as blank diameter over punch diameter [^R0403]
- For a successful cylindrical deep drawing, the drawing ratio must be no greater than 2 [^R0403]
- Exceeding a drawing ratio of 2 requires higher drawing force and causes excessive thinning or cracks in the cup wall [^R0403]
- A linear relation exists between the drawing ratio and the BHF function slope, for all friction coefficients studied [^R0383]
- A second linear relation exists between the drawing ratio and the BHF function intercept, for all friction coefficients studied [^R0383]
- Higher drawing ratios shift the BHF slope and intercept linearly [^R0383]

# Equations
- $DR = \frac{D_b}{D_p}$, where $DR$ is the drawing ratio, $D_b$ is the blank diameter and $D_p$ is the punch diameter [^R0403]

# Practical guidance
- Keep the drawing ratio at or below 2 for a feasible cylindrical draw [^R0403]
- Use the drawing ratio to correlate optimal BHF schedules, since the BHF slope and intercept vary linearly with it [^R0383]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [reduction in deep drawing](/formability_failure/reduction-in-deep-drawing.md)

[^R0383]: Effect of Various Parameters on the Wrinkling In Deep Drawing Cylindrical Cups (2012), p. 4
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 251
