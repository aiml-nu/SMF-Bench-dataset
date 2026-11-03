---
type: Operation
title: adaptive greedy constraint node selection
description: Iterative algorithm that adds constraint nodes at the location of largest reconstruction error, with a neighbour patch, until convergence.
tags: []
sources:
- id: R0521
  resource: /references/R0521.md
  title: Predicting Sheet-Metal Part Form Deviation Using Discrete Inspection Points
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Iterative algorithm that adds constraint nodes at the location of largest reconstruction error, with a neighbour patch, until convergence.

# Key facts

- In each iteration the admissible node with the largest absolute reconstruction error is activated as a new constraint, excluding nodes on sharp edges or tight radii.[^R0521]
- Neighbour nodes located 10 mm to 25 mm from the peak-error node are also activated to improve numerical stability of the local constraint patch.[^R0521]
- A plateau is declared when the RMS range over the last three iterations is below 0.02 mm; a maximum absolute deviation safeguard of 0.05 mm was defined but was not reached in the study.[^R0521]
- Adding three or four neighbours per iteration instead of two gave only marginal RMS reduction (0.224 to 0.217 mm) while increasing constraint nodes from 141 to 231 for the d-pillar.[^R0521]

# Related concepts

- [sparse inspection point reconstruction](/testing_characterisation/sparse-inspection-point-reconstruction.md)
- [root mean square deviation](/testing_characterisation/root-mean-square-deviation.md)
- [compliant finite element stiffness model](/process_design_simulation/compliant-finite-element-stiffness-model.md)

[^R0521]: Predicting Sheet-Metal Part Form Deviation Using Discrete Inspection Points (2026), p. 4, 5
