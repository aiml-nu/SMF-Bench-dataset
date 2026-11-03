---
type: Property
title: strokes per minute
description: Strokes per minute is the rate at which a press completes its stroke cycle, bounded by the press type and its clutch and brake system, and it affects both productivity and tool stress.
tags:
- press
- stroke rate
- productivity
- tool life
- mechanical press
- servo press
aliases:
- stroke per minute
sources:
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strokes per minute is the number of strokes a press can run under normal operation. In mechanical presses it is usually limited by the clutch and brake system. Higher stroke rates raise stamping forces and tool stress, while lowering the rate can delay tool failure at a cost in productivity.

# Key facts

### Limits by press type
- In mechanical presses, strokes per minute is usually limited by the clutch and brake system [^R0489]
- Small 20 to 40 ton mechanical presses may run 50 to 60 strokes/min, 60 to 150 ton presses 30 to 40 strokes/min, and 200 to 300 ton presses 25 to 30 strokes/min [^R0489]
- Smaller pneumatic presses (5 to 20 tons) can run over 120 to 150 strokes/min; larger presses are usually slower [^R0489]
- The servo press in one study could run from 100 up to 760 strokes per minute [^R0484]

### Effect on forces and tools
- Reducing the strokes per minute has a relevant effect on the stamping force and can delay tool failure, though it reduces productivity [^R0484]

# Practical guidance
- Reducing the stroke rate can delay tool failure, but this comes at a productivity cost [^R0484]

# Related concepts

- [maximum pressing force](/process_design_simulation/maximum-pressing-force.md)
- [tool failure](/quality_defects/tool-failure.md)
- [predictive maintenance](/process_design_simulation/predictive-maintenance.md)
- [press stroke](/tooling_equipment/press-stroke.md)

[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 12, 17, 18
[^R0489]: Roll Forming Handbook (2005), p. 62, 65, 71
