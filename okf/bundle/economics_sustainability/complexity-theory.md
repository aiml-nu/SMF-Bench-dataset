---
type: Model
title: complexity theory
description: Information-theoretic cost model in which part complexity in bits is the sum of log ratios of dimensions to tolerances, and manufacturing time scales with that complexity.
tags:
- complexity theory
- information theory
- tolerance
- manufacturing cost
- estimation
- sheet metal
sources:
- id: R0533
  resource: /references/R0533.md
  title: 'Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Complexity theory is a cost model that captures the cost impact of essentially all design detail and gives a rational way to assess design risk [^R0533]. Part complexity is measured in bits as the sum of base-2 logarithms of each dimension divided by its tolerance [^R0533]. Average fabrication time is proportional to this complexity, and the approach is proven for parts made by a single process [^R0533].

# Key facts

### Cost and risk
- The theory gives a rational way to assess design risk [^R0533].
- Parts with tighter tolerances take longer to make or assemble, because the log term grows as tolerance decreases with dimensions fixed [^R0533].
- More complex parts (larger I) take longer to make and carry more cost risk, since the standard deviation of time grows with complexity [^R0533].

### Scope and validation
- Information-theoretic complexity is measured in bits using base-2 logarithms [^R0533].
- The approach is proven for parts made by a single process [^R0533].
- A manual lathe process was found to correlate well with complexity, with estimate accuracy comparable to experienced estimators [^R0533].

# Equations
- $I=\sum_i \log_2(d_i/t_i)$ gives part complexity in bits [^R0533], where $d_i$ is the i-th dimension, $t_i$ is its tolerance, and the sum runs over all dimensions describing the part [^R0533].
- $T=A\cdot I$ gives the average time to fabricate a part by a single process [^R0533], where $T$ is average time, $I$ is complexity, and $A$ is a coefficient determined empirically [^R0533].
- $s_T=s_A\,I$ gives the standard deviation of manufacturing time [^R0533], where $s_T$ is the standard deviation of time and $s_A$ is the standard deviation of coefficient $A$ [^R0533].

# Related concepts

- [manual assembly](/quality_defects/manual-assembly.md)
- [feature mapping problem](/economics_sustainability/feature-mapping-problem.md)
- [learning curve](/economics_sustainability/learning-curve.md)

[^R0533]: Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation) (2010), p. 2, 4, 5
