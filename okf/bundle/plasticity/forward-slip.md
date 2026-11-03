---
type: Property
title: forward slip
description: Forward slip is the relative difference between the exit speed of the work and the roll surface speed, zero at the neutral point.
tags:
- rolling
- forward slip
- neutral point
- roll speed
- exit velocity
- sheet metal forming
sources:
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Forward slip is a measure of the slip between the roll and the sheet, comparing the exit velocity of the work to the roll surface velocity [^R0325][^R0403]. It is the relative difference between the exit work speed and the roll speed [^R0403]. It is zero at the neutral point, where no slip occurs [^R0325][^R0403].

# Key facts
- A neutral (no-slip) point exists on the contact arc where work velocity equals roll velocity; slipping occurs on either side [^R0325].
- Forward slip is positive at roll exit, meaning the work leaves faster than the roll surface [^R0403].
- Forward slip is zero at the neutral point [^R0403].

# Equations
- $S = \frac{v_f - v_r}{v_r}$, where $S$ is forward slip, $v_f$ is exit velocity (work speed) and $v_r$ is roll surface velocity (roll speed) [^R0325][^R0403].

# Related concepts

- [rolling](/process_design_simulation/rolling.md)
- [friction](/tribology/friction.md)

[^R0325]: Metal forming processes (lecture slides) (), p. 55
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 94
