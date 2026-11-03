---
type: Property
title: integration point
description: Number of through-thickness integration points in a shell element that controls the accuracy of springback predictions.
tags: []
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Number of through-thickness integration points in a shell element that controls the accuracy of springback predictions.

# Key facts

- Up to 51 through-thickness integration points may be needed to keep simulated springback within 1% of converged solutions, with 25 often sufficient, whereas typical applied simulations use 3 to 7.[^R0068]
- The required number of integration points depends on R/t, back force and material, and cannot be predicted reliably before simulation; the error oscillates with tension.[^R0068]
- For an assured 1% error with Gauss integration, 17 to 68 points are required depending on R/t and material; Simpson requires 35 to 139.[^R0068]

# Related concepts

- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [shell element](/process_design_simulation/shell-element.md)
- [springback](/springback_residual/springback.md)

[^R0068]: Springback (2006), p. 14, 15, 16
