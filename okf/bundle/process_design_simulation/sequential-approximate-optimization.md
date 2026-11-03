---
type: Operation
title: sequential approximate optimization
description: Optimization approach using a metamodel refined sequentially with FE calculations that run in parallel, treating FE as a black box.
tags: []
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Optimization approach using a metamodel refined sequentially with FE calculations that run in parallel, treating FE as a black box.

# Key facts

- A screening step with a design of experiments reduces the number of design variables before solving, keeping the variables with the largest effects.[^R0085]
- In the hydroforming example, 7 design variables were reduced to 5 after screening, and the optimum was found in about 110 FE simulations run on 16 parallel processors.[^R0085]

# Related concepts

- [response surface methodology](/process_design_simulation/response-surface-methodology.md)
- [design of experiments](/process_design_simulation/design-of-experiments.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 12, 13, 14
