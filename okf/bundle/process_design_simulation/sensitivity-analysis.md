---
type: Test Method
title: sensitivity analysis
description: Sensitivity analysis ranks how strongly each input affects model outputs and in which direction, typically by varying one factor at a time around a baseline or by weight-based influence measures.
tags:
- sensitivity analysis
- springback
- neural network
- input influence
- parameter ranking
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sensitivity analysis is a method to rank how strongly each input influences model outputs and in which direction. One common approach varies one factor at a time around a baseline to rank how strongly each parameter affects the output. A weights-based approach quantifies the percentage influence of each input from neural network weight matrices.

# Key facts

### Weight-based influence (ANN)
- The weights method (Garson/Goh) quantifies percentage influence of each input on each output from the ANN weight matrices [^R0059]
- In one study, the UTS and strain hardening exponent were the most influential inputs; experimental properties together contributed 53.11%, model coefficients K and n 31.61%, and thickness 15.28% [^R0059]

### One-factor-at-a-time (univariate) analysis
- In univariate sensitivity analysis around width 40 mm, thickness 2 mm and radius 2.5 mm, a plus or minus 50 percent change in thickness changed springback by about -16.3 to +42.4 percent, the largest effect among the three factors [^R0395]
- Sheet width had the smallest influence on springback in the sensitivity study [^R0395]

# Equations
- Percentage influence of input $i$ on output $k$: $Q_{ik}(\%)=\frac{\sum_j(|w_{ij}|/\sum_i|w_{ij}|\cdot|v_{jk}|)}{\sum_i\sum_j(|w_{ij}|/\sum_i|w_{ij}|\cdot|v_{jk}|)}\times100$, where $w_{ij}$ are input-to-hidden weights and $v_{jk}$ are hidden-to-output weights [^R0059]

# Practical guidance
- Use the one-factor-at-a-time approach around a stated baseline to see how sensitive the output is to each parameter's plus or minus change [^R0395]

# Related concepts

- [artificial neural network](/process_design_simulation/artificial-neural-network.md)
- [springback](/springback_residual/springback.md)
- [taguchi method](/process_design_simulation/taguchi-method.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 14, 19
[^R0395]: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation (2016), p. 3
