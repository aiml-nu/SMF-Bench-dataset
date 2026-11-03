---
type: Model
title: dynamic programming for process planning
description: Optimisation method splitting multistage drawing into sub-problems on discretised corner radius states, minimising drawing stages and heat treatments.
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

Optimisation method splitting multistage drawing into sub-problems on discretised corner radius states, minimising drawing stages and heat treatments.

# Key facts

- Dynamic programming needs fewer evaluations than exhaustive enumeration for finding optimal multistage drawing plans.[^R0402]
- A state is defined by corner radius, stages since last heat treatment, and cumulative strain severity; the initial state is r_c,0 with zero stages and severity 1.0.[^R0402]
- Discretising the corner radius range into around 300 sub-ranges gave a good balance of solution quality and computation time; too large a step misses optimal plans.[^R0402]

# Equations

- $O_{0j} = \min_{S_i \in P(S_j)} (O_{0i} + O_{ij})$ — minimum objective to reach state j, O_ij combines drawing stages and heat treatments[^R0402]

# Related concepts

- [drawing rate limit](/formability_failure/drawing-rate-limit.md)
- [cumulative strain severity](/formability_failure/cumulative-strain-severity.md)
- [multistage deep drawing of box-shaped parts](/process_design_simulation/multistage-deep-drawing-of-box-shaped-parts.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 138, 139, 146
