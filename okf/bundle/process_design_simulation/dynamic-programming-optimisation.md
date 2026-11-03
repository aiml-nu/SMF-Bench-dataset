---
type: Model
title: dynamic programming optimisation
description: Search method that defines feasible part dimensions at each drawing stage from design rules and selects the stage sequence minimising drawing stages and heat treatments.
tags: []
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Search method that defines feasible part dimensions at each drawing stage from design rules and selects the stage sequence minimising drawing stages and heat treatments.

# Key facts

- The dynamic programming approach uses process design rules to define the search space for part dimensions at each stage, then optimises the number of stages and heat treatments.[^R0402]
- Feasible optimised process plans are validated by finite element analysis before final selection.[^R0402]

# Related concepts

- [multistage deep drawing](/process_design_simulation/multistage-deep-drawing.md)
- [finite element analysis of deep drawing](/process_design_simulation/finite-element-analysis-of-deep-drawing.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 124
