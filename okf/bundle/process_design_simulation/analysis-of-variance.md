---
type: Operation
title: analysis of variance
description: Statistical method that apportions the total variation in forming results among process factors to determine their significance and rank their influence on springback.
tags:
- anova
- springback
- design of experiments
- statistics
- percentage contribution
- sheet metal forming
sources:
- id: R0089
  resource: /references/R0089.md
  title: Optimization strategies and statistical analysis for springback compensation in sheet metal forming
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Analysis of variance (ANOVA) is a statistical method used together with a factorial design of experiments to determine the significance of process parameters on the springback result. It apportions the total variation in results to each process factor so that their influence can be ranked. In the cited study, it was applied to Taguchi results.

# Key facts
- ANOVA is used together with a factorial experiment design (DoE) to statistically analyse the effect of parameters on springback compensation. [^R0089]
- Applied to Taguchi results, ANOVA ranks factors by percentage contribution: friction 63.9%, sheet thickness 30.4%, die radius 5.6%, and blank holder force 0.04%. [^R0359]

# Practical guidance
- Use ANOVA with a factorial DoE when the aim is to statistically determine which process parameters significantly affect springback. [^R0089]

# Related concepts

- [design of experiments](/process_design_simulation/design-of-experiments.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [taguchi method](/process_design_simulation/taguchi-method.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0089]: Optimization strategies and statistical analysis for springback compensation in sheet metal forming (2015), p. 1
[^R0359]: Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method (2023), p. 6, 7
