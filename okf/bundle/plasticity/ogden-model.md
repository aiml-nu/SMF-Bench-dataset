---
type: Model
title: ogden model
description: Empirical hyperelastic model for rubber at high strains using principal stretches.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Empirical hyperelastic model for rubber at high strains using principal stretches.

# Key facts

- The Ogden model is empirical and its parameters are obtained by curve fitting, which becomes difficult for N greater than 2; the usual choice N = 2 needs four parameters.[^R0077]
- Parameters must be rescaled if an Ogden definition differs from the one used by the software.[^R0077]

# Equations

- $W_s=\sum_{p=1}^{N}\frac{\mu_p}{\alpha_p}\left(\lambda_{el1}^{\alpha_p}+\lambda_{el2}^{\alpha_p}+\lambda_{el3}^{\alpha_p}-3\right)$ — Ogden strain energy; mu_p and alpha_p fit parameters, lambda_el principal elastic stretches.[^R0077]

# Related concepts

- [hyperelastic material model](/plasticity/hyperelastic-material-model.md)
- [neo-hookean model](/plasticity/neo-hookean-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 273, 274
