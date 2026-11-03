---
type: Model
title: sobol indices
description: Variance-based sensitivity measures giving the share of output variance from each input (first-order) or including interactions (total).
tags: []
sources:
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Variance-based sensitivity measures giving the share of output variance from each input (first-order) or including interactions (total).

# Key facts

- First-order Sobol index S_i is the variance of the conditional expectation divided by the total output variance; total index includes all interactions.[^R0509]
- The maximum pre-strain and the pre-strain scaling factor together had total Sobol indices summing above 0.9, and the scaling factor was the most sensitive input.[^R0509]

# Equations

- $S_i = \frac{\sigma_p^2(\mu_p(\lambda|x_i))}{\sigma_p^2(\lambda)}$ — First-order Sobol index of input x_i[^R0509]
- $S_i^T = 1 - \frac{\sigma_p^2(\mu_p(\lambda|x_{\sim i}))}{\sigma_p^2(\lambda)}$ — Total Sobol index of input x_i; x_~i denotes all other inputs[^R0509]

# Related concepts

- [uncertainty quantification](/process_design_simulation/uncertainty-quantification.md)
- [prestrain](/hardening_microstructure/prestrain.md)

[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 12
