---
type: Test Method
title: maximum likelihood estimation
description: Statistical fitting method used to estimate power-law and truncated power-law parameters of avalanche size distributions and compare the models.
tags: []
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Statistical fitting method used to estimate power-law and truncated power-law parameters of avalanche size distributions and compare the models.

# Key facts

- Maximum likelihood estimation is used to fit power-law and truncated power-law models to avalanche size data, with the log likelihood ratio R and p-value indicating which model is preferred.[^R0011]
- Least-squares and goodness-of-fit methods are unsuitable for power-law distributions because these have no finite mean or standard deviation; maximum likelihood estimation is applicable regardless.[^R0011]
- For a continuous power law with lower cutoff xmin, the maximum likelihood exponent estimate is tau = 1 + n divided by the sum of ln(xi/xmin); the CCDF exponent is alpha = tau - 1.[^R0011]
- Candidate distributions are compared by a likelihood ratio R; R greater than 0 favours the first distribution, and p below 0.05 is taken as significant.[^R0011]

# Equations

- $\hat{\tau}=1+n\left[\sum_{i=1}^{n}\ln\frac{x_i}{x_{min}}\right]^{-1}$ — Maximum likelihood estimate of power-law exponent tau from n event sizes x_i above cutoff x_min.[^R0011]
- $P(x)=\frac{\tau-1}{x_{min}}\left(\frac{x}{x_{min}}\right)^{-\tau}$ — Continuous power-law probability density with exponent tau above x_min.[^R0011]

# Related concepts

- [truncated power law](/hardening_microstructure/truncated-power-law.md)
- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [power-law scaling](/plasticity/power-law-scaling.md)
- [complementary cumulative distribution function](/testing_characterisation/complementary-cumulative-distribution-function.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 41, 42, 43, 44, 64, 76
