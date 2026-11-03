---
type: Operation
title: compensation method
description: Iterative correction of the forming path using the measured deviation between achieved and target surfaces; a compensation surface is built and reformed.
tags: []
sources:
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Iterative correction of the forming path using the measured deviation between achieved and target surfaces; a compensation surface is built and reformed.

# Key facts

- The compensation vector runs from the scanned (achieved) point to the target point; offsetting the target vertices by this vector creates a compensation surface used to generate the new forming and support paths.[^R0270]
- If the first compensation re-run does not meet requirements, a second compensation can be applied.[^R0270]
- In simulation, the geometric error range of the uncompensated surface of about -16 mm to 12 mm was reduced to about -7 mm to 5 mm with compensation.[^R0270]

# Related concepts

- [springback](/springback_residual/springback.md)
- [deviation analysis](/testing_characterisation/deviation-analysis.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [3d scanning](/testing_characterisation/3d-scanning.md)

[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 6, 8
