---
type: Operation
title: monte carlo simulation
description: Monte Carlo simulation is a random sampling method that propagates input uncertainty to estimate output statistics such as mean, standard deviation, or failure probability.
tags:
- monte carlo
- uncertainty
- sampling
- reliability
- finite element
- surrogate model
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0545
  resource: /references/R0545.md
  title: 'Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Monte Carlo simulation is a sampling method that draws random values from input distributions many times to produce an output distribution. It is used to estimate failure probability and output mean and standard deviation from many random input sets. Direct use of the method is considered impractical for metal forming reliability because each sample requires an expensive finite element run.

# Key facts

### Estimation and output
- Mean and variance of HER are estimated as sample averages over N_MC samples of the surrogate predictions [^R0509]
- The Monte Carlo HER distribution had mean 35.74% and standard deviation 4.65 and was well approximated by a normal distribution (cumulative probability 0.6827 within one sigma) [^R0509]
- In prospective analyses, each run draws one value at random from each input distribution, producing an output distribution that reflects compounded uncertainty [^R0545]

### Practical limits and usage
- Direct Monte Carlo sampling is considered impractical for metal forming reliability because each sample requires an expensive finite element run [^R0406]
- The ISF case study used 10,000 Monte Carlo simulations [^R0545]

# Equations
- $\mu_{p}(\lambda)\approx\frac{1}{N_{MC}}\sum_{i=1}^{N_{MC}}\tilde{\lambda}_i$, where $\mu_p(\lambda)$ is the estimated mean HER, $N_{MC}$ is the number of samples, and $\tilde{\lambda}_i$ is the surrogate prediction for sample $i$ [^R0509]
- $\sigma_{p}^2(\lambda)\approx\frac{1}{N_{MC}}\sum_{i=1}^{N_{MC}}(\tilde{\lambda}_i-\tilde{\mu}_p)^2$, where $\sigma_p^2(\lambda)$ is the estimated HER variance and $\tilde{\mu}_p$ is the estimated mean [^R0509]

# Practical guidance
- Direct Monte Carlo sampling is considered impractical when each sample requires an expensive finite element run, so surrogate predictions are used to supply the many samples needed [^R0406][^R0509]

# Related concepts

- [response surface methodology](/process_design_simulation/response-surface-methodology.md)
- [reliability-based design optimization](/process_design_simulation/reliability-based-design-optimization.md)
- [surrogate model](/process_design_simulation/surrogate-model.md)
- [uncertainty quantification](/process_design_simulation/uncertainty-quantification.md)
- [probability distribution selection](/process_design_simulation/probability-distribution-selection.md)
- [sensitivity analysis](/process_design_simulation/sensitivity-analysis.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 34
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 11, 12
[^R0545]: Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming (2020), p. 7, 9, 11
