---
type: Phenomenon
title: learning curve
description: A learning curve models how per-unit labour time or technology cost falls by a fixed fraction each time cumulative production doubles.
tags:
- learning curve
- wright's law
- manufacturing cost
- cumulative production
- labour time
sources:
- id: R0533
  resource: /references/R0533.md
  title: 'Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation)'
- id: R0545
  resource: /references/R0545.md
  title: 'Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A learning curve is a model of how labour time per unit, or technology cost, decreases as production accumulates. The core assumption is a fixed percentage reduction each time cumulative production doubles. Learning effects were first observed in aircraft manufacturing. Related models such as Wright's law predict cost falling as a function of cumulative production.

# Key facts

### Origin and typical magnitude
- Learning effects were first observed in aircraft manufacturing, where a typical improvement is about 20% between doubled quantities, giving an 80% learning curve [^R0533]
- Wright's law predicts production cost decreases as a function of cumulative production, originally for aeroplane production [^R0545]

### Where learning applies
- Learning occurs in well-managed manual assembly [^R0533]
- In automated assembly, learning occurs only when the robot is improved [^R0533]

### Behaviour of the curve
- Because the improvement is a fixed percentage per doubling, the absolute improvement per unit becomes steeply smaller as production grows [^R0533]

### Comparison with other predictors
- Nagy et al. found Moore's law and Wright's law the best predictors across 62 technologies when no other knowledge is available, and they are typically equivalent [^R0545]
- Process-based cost modeling, which needs detailed cost structure knowledge, can predict future cost without relying on learning curve laws [^R0545]

# Equations
- $L_i = L_0 \, i^{\log f / \log 2}$ gives the labour time of the $i$-th unit, where $L_0$ is the first-unit labour time, $i$ is the unit index, and $f$ is the learning slope (e.g. 0.80), the fraction remaining after each doubling [^R0533]

# Practical guidance
- When no other knowledge is available, Moore's law or Wright's law can be used as predictors of technology cost [^R0545]
- Where detailed cost structure knowledge is available, process-based cost modeling can be used to predict future cost without relying on learning curve laws [^R0545]

# Related concepts

- [manual assembly](/quality_defects/manual-assembly.md)
- [manufacturing cost estimating](/economics_sustainability/manufacturing-cost-estimating.md)
- [process-based cost modeling](/economics_sustainability/process-based-cost-modeling.md)

[^R0533]: Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation) (2010), p. 4
[^R0545]: Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming (2020), p. 5, 6
