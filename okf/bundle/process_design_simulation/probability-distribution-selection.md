---
type: Practice
title: probability distribution selection
description: Choosing input distributions for uncertain LCA inputs using data, physical constraints and the central limit theorem.
tags: []
sources:
- id: R0545
  resource: /references/R0545.md
  title: 'Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Choosing input distributions for uncertain LCA inputs using data, physical constraints and the central limit theorem.

# Key facts

- Uniform distributions are assigned to technology inputs when a range is known but no value is more likely than another.[^R0545]
- The normal distribution is commonly used because the central limit theorem says sums of independent random variables tend toward normality.[^R0545]
- Lognormal or truncated distributions are appropriate for quantities that must be positive, such as physical quantities that cannot be negative.[^R0545]
- Empirical distribution shape can be assessed with histograms, kurtosis and quantile-quantile plots.[^R0545]

# Related concepts

- [monte carlo simulation](/process_design_simulation/monte-carlo-simulation.md)

[^R0545]: Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming (2020), p. 5, 6
