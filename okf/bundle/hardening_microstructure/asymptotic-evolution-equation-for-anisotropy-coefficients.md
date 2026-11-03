---
type: Equation
title: asymptotic evolution equation for anisotropy coefficients
description: An exponential saturating law describing how each anisotropy coefficient changes with plastic work, avoiding divergence outside the characterised range.
tags: []
sources:
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

An exponential saturating law describing how each anisotropy coefficient changes with plastic work, avoiding divergence outside the characterised range.

# Key facts

- The evolution equation was designed to approach an asymptotic value, preventing the yield function parameters from diverging beyond the characterisation range.[^R0046]
- The exponent n was fixed at 1.0 for Q&P 980 steel, while niobium fits used exponents between about 0.2 and 40.[^R0046]

# Equations

- $\alpha_j = \alpha_j^0 + \alpha_j^{\Delta}\left(1 - e^{-(c_j^{\omega}\omega)^{n_j^{\varpi}}}\right)$ — Anisotropy coefficient alpha_j as function of plastic work omega; alpha0 initial value, alpha-delta total change, c controls speed, n controls shape[^R0046]

# Related concepts

- [evolutionary yield function](/plasticity/evolutionary-yield-function.md)
- [plastic work](/hardening_microstructure/plastic-work.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 12, 14
