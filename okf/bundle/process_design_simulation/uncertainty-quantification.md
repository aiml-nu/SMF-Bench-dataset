---
type: Operation
title: uncertainty quantification
description: Systematic characterisation of how input scatter propagates to output scatter using surrogate models, Monte Carlo sampling and sensitivity analysis.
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

Systematic characterisation of how input scatter propagates to output scatter using surrogate models, Monte Carlo sampling and sensitivity analysis.

# Key facts

- A surrogate neural network trained on 1000 finite element simulations was combined with Monte Carlo sampling to characterise HER variation, with a convergence check showing that 2^14 = 16384 samples was enough.[^R0509]
- Five input variables (hole edge quality, maximum pre-strain, pre-strain scaling factor, friction coefficient, fracture strain) were modelled as normal distributions.[^R0509]

# Related concepts

- [monte carlo simulation](/process_design_simulation/monte-carlo-simulation.md)
- [sobol indices](/process_design_simulation/sobol-indices.md)
- [surrogate model](/process_design_simulation/surrogate-model.md)

[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 9, 11, 12
