---
type: Model
title: arruda-boyce model
description: Hyperelastic model derived from Langevin statistics of polymer chains, with chain segment count N.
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

Hyperelastic model derived from Langevin statistics of polymer chains, with chain segment count N.

# Key facts

- Arruda and Boyce derived the model from Langevin statistics of polymer chains, truncating the series after five terms.[^R0077]
- The model is described by two parameters, mu0 and N, and is sometimes called the eight-chain model since it was derived for N = 8.[^R0077]

# Equations

- $W_s=\mu_0\sum_{p=1}^{5}\frac{c_p}{\lambda_m^{2(p-1)}}(I_1^p-(3)^p)$ — Arruda-Boyce strain energy using chain-stretch coefficients c_p and first invariant I1.[^R0077]

# Related concepts

- [hyperelastic material model](/plasticity/hyperelastic-material-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 275, 276
