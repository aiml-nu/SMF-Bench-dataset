---
type: Operation
title: iterative compensation method
description: Heuristic loop that runs forming and springback simulations, measures node deviation from the desired shape, and moves the die nodes opposite to the deviation without parameterising the tool.
tags: []
sources:
- id: R0088
  resource: /references/R0088.md
  title: A method for modifying the forming tool geometry in order to compensate for springback effects
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Heuristic loop that runs forming and springback simulations, measures node deviation from the desired shape, and moves the die nodes opposite to the deviation without parameterising the tool.

# Key facts

- The method requires no parameterised tool model and no classical optimisation to find the geometry for the next iteration.[^R0088]
- Each iteration maps the nodal deviation of the sprung blank onto the die surface and moves die nodes in the opposite direction to the springback displacement.[^R0088]
- A scaling factor on the modification vector of 1.0 for the first iteration, 0.5 for the next two and 0.2 for later iterations gave reasonable convergence on the demonstration model.[^R0088]
- In the demonstration the sheet after springback was close to the desired shape after about three iterations and did not noticeably improve after five, probably because the deviation was of the same order as the accuracy of the implicit springback solution.[^R0088]

# Related concepts

- [tool compensation](/springback_residual/tool-compensation.md)
- [springback](/springback_residual/springback.md)
- [finite element mesh](/process_design_simulation/finite-element-mesh.md)
- [deviation mapping](/process_design_simulation/deviation-mapping.md)
- [response surface methodology](/process_design_simulation/response-surface-methodology.md)

[^R0088]: A method for modifying the forming tool geometry in order to compensate for springback effects (2003), p. 3, 4, 5, 8, 9
