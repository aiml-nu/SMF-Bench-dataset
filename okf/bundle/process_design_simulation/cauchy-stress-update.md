---
type: Operation
title: cauchy stress update
description: Incremental update of the Cauchy stress in a finite element constitutive integration, adding a stress increment driven by the plastic potential strain increment.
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

Incremental update of the Cauchy stress in a finite element constitutive integration, adding a stress increment driven by the plastic potential strain increment.

# Key facts

- In the evolutionary yield model, the Cauchy stress at iteration k+1 is obtained by adding to the stress at iteration k a stress increment that equals the stiffness-type derivative of stress with respect to the potential plastic strain increment, multiplied by the potential plastic strain increment.[^R0046]

# Equations

- $\sigma^{k+1}_{n+1} = \sigma^{k}_{n+1} + \Delta\sigma^{k}_{n+1} = \sigma^{k}_{n+1} + \left(\frac{\partial\sigma}{\partial\Delta\varepsilon^{pot}}\right)^{k}_{n+1}\delta\,\Delta\varepsilon^{pot,k}_{n+1}$ — Iterative update of the Cauchy stress sigma at time step n+1 and iteration k; delta is a scalar-type factor applied to the potential plastic strain increment Delta epsilon^pot; the superscript k denotes the iteration index.[^R0046]

# Related concepts

- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [plastic work](/hardening_microstructure/plastic-work.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 29
