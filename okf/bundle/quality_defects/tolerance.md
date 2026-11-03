---
type: Property
title: tolerance
description: Tolerance is the permissible variation of a dimension, classified as bilateral or unilateral and grouped for roll formed parts.
tags:
- tolerance
- roll forming
- dimensions
- stacked tolerance
- bilateral
- unilateral
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tolerance is the permissible variation of a dimension from its nominal value. It can be bilateral, giving plus and minus limits, or unilateral, allowing variation in one direction only. For roll formed parts, tolerances are grouped into categories and accumulated tolerances combine individual ones. [^R0491]

# Key facts

### Classification
- Bilateral tolerance gives plus and minus limits; unilateral tolerance allows variation in one direction only. [^R0491]
- Roll formed tolerances fall into five groups: length, section dimensions, straightness, features such as holes and dimples, and other items such as burr and appearance. [^R0491]

### Stacked and accumulated tolerance
- Accumulated stacked tolerance is the root sum of squares of individual tolerances, but roll formed cell coverage is specified independently. [^R0491]

### Thickness effects
- The outside dimension of a U channel fluctuates with material thickness because the inside dimension is fixed by the roll. [^R0491]
- A 0.078 in steel can vary the outside dimension by about 0.02 in. [^R0491]
- A tolerance of plus or minus 0.1 mm on outside dimension is unrealistic when thickness tolerance alone requires plus or minus 0.26 mm. [^R0491]

# Equations
- $t_{\text{acc}}=\sqrt{t_1^2+t_2^2+t_3^2+\cdots+t_n^2}$, where $t_{\text{acc}}$ is the accumulated stacked tolerance and $t_i$ are the $n$ individual tolerances. [^R0491]

# Practical guidance
- Specify outside-dimension tolerances with allowance for material thickness variation, since thickness tolerance alone can exceed a tight outside-dimension tolerance. [^R0491]

# Related concepts

- [springback](/springback_residual/springback.md)
- [dimensioning](/process_design_simulation/dimensioning.md)

[^R0491]: Roll Forming Handbook (2005), p. 82, 83, 84
