---
type: Process
title: roll design
description: Design of the sequence of roll contours (passes) that progressively bend a strip into a target profile, covering roll dimensions, pass lines, flower patterns and bending angles.
tags:
- roll forming
- roll design
- pass design
- flower pattern
- hot roll forming
- tooling
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Roll design is the process of defining the sequence of roll contours, or passes, that progressively bend a strip into a target profile. It covers roll diameters, pass lines, flower patterns and bending angles. Traditional methods assume that material thickness stays constant during forming.[^R0490][^R0491]

# Key facts

### Scale and complexity
- A single roll set can contain several hundred to thousands of interrelated dimensions, within a roll, between top and bottom rolls in a pass, and across all passes.[^R0490]
- Most roll forming sets contain about 40 to 500 rolls and spacers.[^R0490][^R0490]

### Methods
- Computer-aided roll design replaces tedious manual trigonometry and redrawing, and saves designs for later replotting or modification.[^R0490]
- Roll designers moved from log-table trigonometry to mechanical and then electronic calculators, and finally to computers.[^R0490]

### Thickness assumptions and hot forming
- Traditional roll design assumes material thickness does not change during roll forming.[^R0491]
- Manual or computer-aided methods can be applied to hot roll forming when thickness is unchanged or reduced only in a small portion of the cross-section.[^R0491]
- Hot material has considerably lower strength and higher elongation, so fewer passes are required to reach the finished shape, especially for thick material.[^R0491]
- When a substantial part of the cross-section is thinned, material flow differs and the design may need to be a hybrid of traditional roll forming and hot section rolling design.[^R0491]

# Practical guidance
- Use computer-aided roll design to manage the large number of interrelated dimensions and to store designs for later modification.[^R0490]
- For hot roll forming, apply traditional methods only when thickness change is small; otherwise consider a hybrid approach with hot section rolling design.[^R0491]

# Related concepts

- [flower pattern](/process_design_simulation/flower-pattern.md)
- [pass line](/tooling_equipment/pass-line.md)
- [bending angle](/springback_residual/bending-angle.md)
- [blank size calculation](/process_design_simulation/blank-size-calculation.md)
- [roll marking system](/quality_defects/roll-marking-system.md)
- [hot roll forming](/rate_temperature/hot-roll-forming.md)
- [thickness reduction](/process_design_simulation/thickness-reduction.md)

[^R0490]: Roll Forming Handbook (2005), p. 145, 153
[^R0491]: Roll Forming Handbook (2005), p. 229
