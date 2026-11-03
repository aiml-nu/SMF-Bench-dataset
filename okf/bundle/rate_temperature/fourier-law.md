---
type: Equation
title: fourier law
description: Heat flux is proportional to the negative temperature gradient; heat flows from hot to cold.
tags: []
sources:
- id: R0581
  resource: /references/R0581.md
  title: 'Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Heat flux is proportional to the negative temperature gradient; heat flows from hot to cold.

# Key facts

- Heat flux is proportional to the negative temperature gradient, so heat always flows toward decreasing temperature.[^R0581]
- Thermal conductivity is measured experimentally by heating one end of a sample at a known power and cooling the other, waiting for steady state, and using the heat rate, length and temperature difference.[^R0581]
- For anisotropic materials the flux is q = -C grad(T), with C a symmetric positive definite matrix.[^R0581]

# Equations

- $\mathbf{q} = -k\,\mathrm{grad}(T)$ — Fourier law for isotropic material; q heat flux vector, k thermal conductivity, T temperature[^R0581]
- $k = -\frac{\dot{Q} L}{S (T_2 - T_1)}$ — Experimental conductivity; Q-dot heat power, L distance between measurement points, S cross-section area, T1 and T2 temperatures[^R0581]

# Related concepts

- [heat equation](/rate_temperature/heat-equation.md)
- [thermal conductivity](/rate_temperature/thermal-conductivity.md)

[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3, 4
