---
type: Equation
title: true stress-strain fit for ARB simulation
description: Saturation-type flow law used to fit large-strain stress-strain data for ARB simulations.
tags: []
sources:
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Saturation-type flow law used to fit large-strain stress-strain data for ARB simulations.

# Key facts

- True stress is fitted to large strain with an exponential saturation form in which s0 is initial stress, s1 a constant, epsilon_c a characteristic strain and n an exponent.[^R0517]

# Equations

- $\sigma = \sigma_0 + \sigma_1\left(1-\exp\left(-\left(\frac{\varepsilon}{\varepsilon_c}\right)^n\right)\right)$ — True flow stress sigma versus true strain epsilon; sigma0 initial stress, sigma1 constant, epsilon_c characteristic strain, n exponent.[^R0517]

# Related concepts

- [accumulative roll bonding](/plasticity/accumulative-roll-bonding.md)
- [work-hardening exponent](/hardening_microstructure/work-hardening-exponent.md)

[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 26
