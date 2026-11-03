---
type: Operation
title: strip layout
description: Strip layout is the planned arrangement of blanks and operations along a metal strip in a stamping die, fixing stations, pitch, strip width and feeding.
tags:
- strip layout
- progressive die
- material utilization
- pitch
- stamping
- die design
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0530
  resource: /references/R0530.md
  title: Stamping strip layout for optimal raw material utilization
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strip layout is the planned arrangement of blanks and operations along a metal strip in a stamping die. It fixes the number of stations, the pitch, the strip width and the feeding arrangement. It determines how much material each part consumes and therefore strongly affects material utilization and cost.

# Key facts

### Material consumption and cost
- Strip layout determines how much raw material is consumed per part; because the die runs at high volume, small per-part inefficiencies accumulate into large material waste over the die life. [^R0530]
- Raw material typically represents 75% or more of total costs in stamping facilities, so die design strongly affects operating cost. [^R0530]
- Once tooling is built, the material waste per part is fixed for the tool life, so waste should be minimised at the design stage. [^R0530]

### Strip width and blank placement
- Strip width is set to the minimum width needed by the blank at a given orientation, and blanks may not overlap. [^R0530]

### Elements fixed by the layout
- The strip layout fixes the layout angle, material width and pitch, the burr side and forming direction, the number of stations and the operation sequence. [^R0402]
- A good strip layout addresses feeding, piloting, parting and precision control, and can guide less experienced designers. [^R0402]

# Practical guidance
- Minimise material waste per part at the design stage, since it cannot be changed after the tooling is built. [^R0530]
- Set strip width to the minimum the blank requires in its chosen orientation, keeping blanks from overlapping. [^R0530]
- Address feeding, piloting, parting and precision control within the layout. [^R0402]

# Related concepts

- [material utilisation](/economics_sustainability/material-utilization.md)
- [progressive die stamping](/tooling_equipment/progressive-die-stamping.md)
- [blank orientation](/process_design_simulation/blank-orientation.md)
- [pitch](/process_design_simulation/progression.md)
- [minkowski sum](/process_design_simulation/minkowski-sum.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 20
[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 1, 2
